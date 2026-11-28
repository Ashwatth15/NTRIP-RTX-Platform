"""
Autonomous NTRIP Server (Source Ingest & Upstream Forwarder).
Supports:
- Hardware Serial COM ports (via pyserial)
- Network TCP sockets
- Simulated / Replay RTCM3 sources
- Automatic reconnection with exponential backoff
- NTRIP 1.0 (SOURCE) and NTRIP 2.0 (POST) protocols
- Real-time telemetry tracking (throughput, connection state, error logging)
"""

import asyncio
import logging
import time
from typing import Optional, Dict, Any, Callable
import base64

logger = logging.getLogger("ntrip.server")

class NtripServer:
    def __init__(
        self,
        caster_host: str = "127.0.0.1",
        caster_port: int = 2101,
        mountpoint: str = "BASE01",
        password: str = "secret",
        source_type: str = "SIMULATOR", # "SERIAL", "TCP", "SIMULATOR", "FILE"
        serial_port: Optional[str] = None,
        serial_baud: int = 115200,
        tcp_source_host: Optional[str] = None,
        tcp_source_port: Optional[int] = None,
        ntrip_version: str = "1.0",      # "1.0" or "2.0"
        user_agent: str = "MajorProjectServer/1.0"
    ):
        self.caster_host = caster_host
        self.caster_port = caster_port
        self.mountpoint = mountpoint.strip().lstrip('/')
        self.password = password
        self.source_type = source_type.upper()
        self.serial_port = serial_port
        self.serial_baud = serial_baud
        self.tcp_source_host = tcp_source_host
        self.tcp_source_port = tcp_source_port
        self.ntrip_version = ntrip_version
        self.user_agent = user_agent

        # Runtime status
        self.is_running = False
        self.status = "DISCONNECTED" # "DISCONNECTED", "CONNECTING", "CONNECTED", "RECONNECTING", "ERROR"
        self.last_error: Optional[str] = None
        self.bytes_sent = 0
        self.packets_sent = 0
        self.connected_at: Optional[float] = None
        self.last_sent_time: Optional[float] = None

        # Custom data source callback (used by internal simulator or test runner)
        self.external_source_queue: Optional[asyncio.Queue[bytes]] = None

        # Background task handle
        self._worker_task: Optional[asyncio.Task] = None
        self._source_task: Optional[asyncio.Task] = None

        # Event callbacks
        self.on_status_change: Optional[Callable[[str, str], None]] = None
        self.on_log_event: Optional[Callable[[str, str, str, Dict[str, Any]], None]] = None

    def log_event(self, level: str, message: str, meta: Optional[Dict[str, Any]] = None):
        """Dispatches event to logger and registered callbacks."""
        log_msg = f"[SERVER /{self.mountpoint.upper()}] {message}"
        if level == "INFO":
            logger.info(log_msg)
        elif level == "WARNING":
            logger.warning(log_msg)
        elif level == "ERROR":
            logger.error(log_msg)

        if self.on_log_event:
            try:
                self.on_log_event(level, "SERVER", message, meta or {})
            except Exception as e:
                logger.error(f"Error in server log callback: {e}")

    def set_status(self, new_status: str, error: Optional[str] = None):
        self.status = new_status
        self.last_error = error
        if self.on_status_change:
            try:
                self.on_status_change(self.mountpoint, new_status)
            except Exception:
                pass

    async def start(self):
        """Starts the NTRIP Server worker loop."""
        if self.is_running:
            return
        self.is_running = True
        self.external_source_queue = asyncio.Queue(maxsize=100)
        self._worker_task = asyncio.create_task(self._main_loop())
        self.log_event("INFO", f"NTRIP Server started for mountpoint /{self.mountpoint.upper()} (Source: {self.source_type})")

    async def stop(self):
        """Gracefully terminates the NTRIP Server."""
        self.is_running = False
        self.set_status("DISCONNECTED")
        if self._worker_task and not self._worker_task.done():
            self._worker_task.cancel()
        if self._source_task and not self._source_task.done():
            self._source_task.cancel()
        self.log_event("INFO", f"NTRIP Server stopped for mountpoint /{self.mountpoint.upper()}")

    def push_rtcm_data(self, data: bytes):
        """Allows simulator or external generator to feed RTCM bytes directly."""
        if self.external_source_queue and self.is_running:
            try:
                self.external_source_queue.put_nowait(data)
            except asyncio.QueueFull:
                pass

    async def _main_loop(self):
        """Main loop that maintains Caster connection and streams data with auto-reconnect."""
        backoff_seconds = 1.0

        while self.is_running:
            caster_writer: Optional[asyncio.StreamWriter] = None
            try:
                self.set_status("CONNECTING")
                self.log_event("INFO", f"Connecting to Caster at {self.caster_host}:{self.caster_port}...")

                # 1. Open TCP connection to Caster
                reader, writer = await asyncio.wait_for(
                    asyncio.open_connection(self.caster_host, self.caster_port),
                    timeout=5.0
                )
                caster_writer = writer

                # 2. Perform Handshake
                if self.ntrip_version == "2.0":
                    auth_token = base64.b64encode(f"source:{self.password}".encode()).decode()
                    request = (
                        f"POST /{self.mountpoint} HTTP/1.1\r\n"
                        f"Host: {self.caster_host}:{self.caster_port}\r\n"
                        f"User-Agent: {self.user_agent}\r\n"
                        f"Authorization: Basic {auth_token}\r\n"
                        f"Ntrip-Version: Ntrip/2.0\r\n"
                        f"Content-Type: gnss/data\r\n"
                        f"\r\n"
                    )
                else:
                    # NTRIP 1.0 standard
                    request = (
                        f"SOURCE {self.password} /{self.mountpoint}\r\n"
                        f"Source-Agent: {self.user_agent}\r\n"
                        f"\r\n"
                    )

                writer.write(request.encode('utf-8'))
                await writer.drain()

                # Read handshake response
                response_line = await asyncio.wait_for(reader.readline(), timeout=5.0)
                resp_text = response_line.decode('utf-8', errors='ignore').strip()

                if "ICY 200 OK" not in resp_text and "200 OK" not in resp_text:
                    raise ConnectionError(f"Caster handshake failed: {resp_text}")

                self.set_status("CONNECTED")
                self.connected_at = time.time()
                backoff_seconds = 1.0
                self.log_event("INFO", f"Handshake successful. Streaming RTCM corrections to Caster for /{self.mountpoint.upper()}")

                # 3. Stream data from source to Caster
                await self._stream_source_to_caster(writer)

            except asyncio.CancelledError:
                break
            except Exception as e:
                self.set_status("RECONNECTING", str(e))
                self.log_event("WARNING", f"Connection lost: {e}. Reconnecting in {backoff_seconds:.1f}s...")
                await asyncio.sleep(backoff_seconds)
                backoff_seconds = min(backoff_seconds * 1.5, 10.0)
            finally:
                if caster_writer:
                    try:
                        caster_writer.close()
                        await caster_writer.wait_closed()
                    except Exception:
                        pass

    async def _stream_source_to_caster(self, writer: asyncio.StreamWriter):
        """Continuously reads bytes from chosen source and writes to Caster."""
        # Case A: Real Hardware Serial Port
        if self.source_type == "SERIAL" and self.serial_port:
            await self._stream_serial_source(writer)

        # Case B: Real Hardware TCP Port (e.g. Septentrio/Trimble Base station over LAN)
        elif self.source_type == "TCP" and self.tcp_source_host and self.tcp_source_port:
            await self._stream_tcp_source(writer)

        # Case C: Simulator / External Queue Source
        else:
            await self._stream_queue_source(writer)

    async def _stream_queue_source(self, writer: asyncio.StreamWriter):
        """Reads chunks from the internal queue (simulator/replay) and pushes to Caster."""
        while self.is_running and self.status == "CONNECTED":
            if self.external_source_queue:
                chunk = await self.external_source_queue.get()
                writer.write(chunk)
                await writer.drain()
                self.bytes_sent += len(chunk)
                self.packets_sent += 1
                self.last_sent_time = time.time()
                self.external_source_queue.task_done()
            else:
                await asyncio.sleep(0.1)

    async def _stream_tcp_source(self, writer: asyncio.StreamWriter):
        """Ingests raw RTCM stream from an external hardware TCP base station."""
        self.log_event("INFO", f"Connecting to hardware TCP Base at {self.tcp_source_host}:{self.tcp_source_port}...")
        src_reader, src_writer = await asyncio.open_connection(self.tcp_source_host, self.tcp_source_port)
        try:
            while self.is_running and self.status == "CONNECTED":
                chunk = await src_reader.read(2048)
                if not chunk:
                    break
                writer.write(chunk)
                await writer.drain()
                self.bytes_sent += len(chunk)
                self.packets_sent += 1
                self.last_sent_time = time.time()
        finally:
            src_writer.close()
            await src_writer.wait_closed()

    async def _stream_serial_source(self, writer: asyncio.StreamWriter):
        """Ingests raw RTCM stream from a physical GNSS Base receiver connected via Serial COM."""
        import serial
        self.log_event("INFO", f"Opening hardware Serial port {self.serial_port} at {self.serial_baud} baud...")
        ser = serial.Serial(self.serial_port, self.serial_baud, timeout=1.0)
        try:
            loop = asyncio.get_running_loop()
            while self.is_running and self.status == "CONNECTED":
                # Run blocking serial read in executor
                chunk = await loop.run_in_executor(None, ser.read, 1024)
                if chunk:
                    writer.write(chunk)
                    await writer.drain()
                    self.bytes_sent += len(chunk)
                    self.packets_sent += 1
                    self.last_sent_time = time.time()
                else:
                    await asyncio.sleep(0.01)
        finally:
            ser.close()

    def get_status_summary(self) -> Dict[str, Any]:
        """Returns runtime status for REST API and dashboard."""
        return {
            "mountpoint": self.mountpoint.upper(),
            "status": self.status,
            "source_type": self.source_type,
            "caster_target": f"{self.caster_host}:{self.caster_port}",
            "bytes_sent": self.bytes_sent,
            "packets_sent": self.packets_sent,
            "connected_at": self.connected_at,
            "last_sent_time": self.last_sent_time,
            "last_error": self.last_error
        }
