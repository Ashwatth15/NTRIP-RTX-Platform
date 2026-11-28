"""
High-Performance Asynchronous NTRIP Caster.
Supports:
- NTRIP 1.0 (ICY) and NTRIP 2.0 (HTTP/1.1)
- Dynamic Mountpoint Registry
- Sourcetable Generation
- Multi-client Broadcast Multiplexing
- RTCM3 Header Decoding & CRC-24Q Validation
- Real-time NMEA GGA Uplink Parsing from Rovers
- Event Hooks for Database & WebSocket Telemetry
"""

import asyncio
import base64
import time
import logging
from typing import Dict, Any, Optional, Callable, List

from .rtcm_decoder import RTCMDecoder, RTCMFrame
from .nmea_parser import parse_nmea_gga
from .sourcetable import Sourcetable, MountpointEntry
from .buffer import MountpointStreamBuffer, ClientSubscription

logger = logging.getLogger("ntrip.caster")

class NtripCaster:
    def __init__(
        self,
        host: str = "0.0.0.0",
        port: int = 2101,
        identifier: str = "MajorProjectCaster",
        operator: str = "AcademicRTK",
        country: str = "IND"
    ):
        self.host = host
        self.port = port
        self.identifier = identifier
        self.operator = operator
        self.country = country

        self.sourcetable = Sourcetable(
            caster_host="127.0.0.1",
            caster_port=port,
            caster_identifier=identifier,
            operator=operator,
            country=country
        )

        # In-memory mountpoints and stream buffers
        self.stream_buffers: Dict[str, MountpointStreamBuffer] = {}
        self.mountpoint_passwords: Dict[str, str] = {}
        self.mountpoint_decoders: Dict[str, RTCMDecoder] = {}
        self.mountpoint_stats: Dict[str, Dict[str, Any]] = {}

        # Authorized client users: username -> password
        self.client_auth: Dict[str, str] = {}

        # Active rover client sessions: client_id -> info
        self.active_clients: Dict[str, Dict[str, Any]] = {}
        # Active source server sessions: mountpoint -> info
        self.active_sources: Dict[str, Dict[str, Any]] = {}

        # Running server instance
        self.server: Optional[asyncio.Server] = None
        self.is_running = False
        self.start_time: float = 0.0

        # Event callbacks
        self.on_log_event: Optional[Callable[[str, str, str, Dict[str, Any]], None]] = None
        self.on_session_event: Optional[Callable[[str, str, Dict[str, Any]], None]] = None

    def log_event(self, level: str, component: str, message: str, meta: Optional[Dict[str, Any]] = None):
        """Dispatches event to logger and registered callbacks."""
        log_msg = f"[{component}] {message}"
        if level == "INFO":
            logger.info(log_msg)
        elif level == "WARNING":
            logger.warning(log_msg)
        elif level == "ERROR":
            logger.error(log_msg)

        if self.on_log_event:
            try:
                self.on_log_event(level, component, message, meta or {})
            except Exception as e:
                logger.error(f"Error in log callback: {e}")

    def register_mountpoint(
        self,
        mountpoint: str,
        password: str,
        format_type: str = "RTCM 3.3",
        identifier: str = "CampusBase",
        latitude: float = 28.6139,
        longitude: float = 77.2090,
        carrier: int = 2,
        nav_system: str = "GPS+GLO+GAL+BDS"
    ):
        """Registers a mountpoint in the Caster sourcetable and streaming engine."""
        mount = mountpoint.strip().lstrip('/').lower()
        self.mountpoint_passwords[mount] = password
        self.stream_buffers[mount] = MountpointStreamBuffer(mount)
        self.mountpoint_decoders[mount] = RTCMDecoder()
        self.mountpoint_stats[mount] = {
            "bytes_received": 0,
            "packets_received": 0,
            "last_packet_time": 0.0,
            "bps": 0,
            "packet_counts": {},
            "base_position": {"lat": latitude, "lon": longitude, "alt": 0.0}
        }

        entry = MountpointEntry(
            mountpoint=mount.upper(),
            identifier=identifier,
            format_type=format_type,
            carrier=carrier,
            nav_system=nav_system,
            latitude=latitude,
            longitude=longitude
        )
        self.sourcetable.add_mountpoint(entry)
        self.log_event("INFO", "CASTER", f"Registered mountpoint /{mount.upper()}")

    def add_client_credentials(self, username: str, password: str):
        """Registers username and password for Rover client authentication."""
        self.client_auth[username] = password

    async def start(self):
        """Launches the TCP server."""
        self.start_time = time.time()
        self.is_running = True
        self.server = await asyncio.start_server(self._handle_connection, self.host, self.port)
        self.log_event("INFO", "CASTER", f"NTRIP Caster listening on TCP {self.host}:{self.port}")

    async def stop(self):
        """Gracefully terminates the Caster."""
        self.is_running = False
        if self.server:
            self.server.close()
            await self.server.wait_closed()
        for buf in self.stream_buffers.values():
            buf.close_all()
        self.log_event("INFO", "CASTER", "NTRIP Caster stopped.")

    async def _handle_connection(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter):
        """Dispatches new TCP socket connection based on NTRIP protocol line."""
        peer = writer.get_extra_info('peername')
        client_ip = peer[0] if peer else "unknown"
        client_port = peer[1] if peer else 0

        try:
            # Read first line (up to 1024 bytes)
            raw_line = await reader.readline()
            if not raw_line:
                writer.close()
                await writer.wait_closed()
                return

            line = raw_line.decode('utf-8', errors='ignore').strip()
            parts = line.split()
            if not parts:
                writer.close()
                await writer.wait_closed()
                return

            method = parts[0].upper()

            # Case 1: NTRIP 1.0 Source Ingest: "SOURCE password /mountpoint"
            if method == "SOURCE":
                password = parts[1] if len(parts) > 1 else ""
                mountpoint = parts[2] if len(parts) > 2 else ""
                headers = await self._read_headers(reader)
                await self._handle_source_ingestion(
                    reader, writer, mountpoint, password, headers, client_ip, client_port, is_ntrip2=False
                )

            # Case 2: NTRIP 2.0 Source Ingest: "POST /mountpoint HTTP/1.1"
            elif method == "POST":
                mountpoint = parts[1] if len(parts) > 1 else ""
                headers = await self._read_headers(reader)
                auth_header = headers.get("authorization", "")
                username, password = self._decode_basic_auth(auth_header)
                await self._handle_source_ingestion(
                    reader, writer, mountpoint, password, headers, client_ip, client_port, is_ntrip2=True
                )

            # Case 3: HTTP GET (Sourcetable Discovery OR Rover Subscription)
            elif method == "GET":
                path = parts[1] if len(parts) > 1 else "/"
                headers = await self._read_headers(reader)

                clean_path = path.strip().lstrip('/')
                # If root or /sourcetable -> Sourcetable Request
                if not clean_path or clean_path.lower() in ("sourcetable", "sourcetable.txt"):
                    await self._handle_sourcetable_request(writer, client_ip)
                else:
                    # Client Mountpoint Subscription: "GET /BASE01 HTTP/1.1"
                    await self._handle_client_subscription(
                        reader, writer, clean_path, headers, client_ip, client_port
                    )

            else:
                writer.write(b"HTTP/1.0 400 Bad Request\r\n\r\n")
                await writer.drain()
                writer.close()
                await writer.wait_closed()

        except Exception as e:
            logger.debug(f"Connection exception from {client_ip}:{client_port}: {e}")
            try:
                writer.close()
                await writer.wait_closed()
            except Exception:
                pass

    async def _read_headers(self, reader: asyncio.StreamReader) -> Dict[str, str]:
        """Reads HTTP-style headers until empty line."""
        headers = {}
        while True:
            line_bytes = await reader.readline()
            if not line_bytes or line_bytes in (b'\r\n', b'\n'):
                break
            line = line_bytes.decode('utf-8', errors='ignore').strip()
            if ':' in line:
                k, v = line.split(':', 1)
                headers[k.strip().lower()] = v.strip()
        return headers

    def _decode_basic_auth(self, auth_header: str) -> tuple[str, str]:
        """Decodes standard Basic Auth header."""
        if not auth_header or not auth_header.startswith("Basic "):
            return "", ""
        try:
            encoded = auth_header[6:].strip()
            decoded = base64.b64decode(encoded).decode('utf-8', errors='ignore')
            if ':' in decoded:
                user, pwd = decoded.split(':', 1)
                return user, pwd
            return decoded, ""
        except Exception:
            return "", ""

    async def _handle_sourcetable_request(self, writer: asyncio.StreamWriter, client_ip: str):
        """Sends sourcetable response to client and closes connection."""
        self.log_event("INFO", "CASTER", f"Sourcetable requested from {client_ip}")
        resp = self.sourcetable.generate_http_response()
        writer.write(resp)
        await writer.drain()
        writer.close()
        await writer.wait_closed()

    async def _handle_source_ingestion(
        self,
        reader: asyncio.StreamReader,
        writer: asyncio.StreamWriter,
        mountpoint: str,
        password: str,
        headers: Dict[str, str],
        client_ip: str,
        client_port: int,
        is_ntrip2: bool
    ):
        """Handles incoming RTCM correction stream from an NTRIP Server."""
        mount = mountpoint.strip().lstrip('/').lower()

        # Check mountpoint existence and password
        expected_pass = self.mountpoint_passwords.get(mount)
        if expected_pass is None or expected_pass != password:
            self.log_event("WARNING", "CASTER", f"Source rejected for /{mount.upper()} from {client_ip}: Invalid password")
            writer.write(b"HTTP/1.0 401 Unauthorized\r\n\r\n" if not is_ntrip2 else b"HTTP/1.1 401 Unauthorized\r\n\r\n")
            await writer.drain()
            writer.close()
            await writer.wait_closed()
            return

        # Check if source already connected
        buf = self.stream_buffers.get(mount)
        if not buf:
            buf = MountpointStreamBuffer(mount)
            self.stream_buffers[mount] = buf

        # Handshake confirmation
        if is_ntrip2:
            writer.write(b"HTTP/1.1 200 OK\r\nServer: MajorProjectCaster/2.0\r\nNtrip-Version: Ntrip/2.0\r\nConnection: close\r\n\r\n")
        else:
            writer.write(b"ICY 200 OK\r\n\r\n")
        await writer.drain()

        buf.source_connected = True
        buf.source_ip = client_ip
        agent = headers.get("user-agent") or headers.get("source-agent") or "UnknownServer"

        source_info = {
            "mountpoint": mount.upper(),
            "client_ip": client_ip,
            "client_port": client_port,
            "user_agent": agent,
            "connected_at": time.time(),
            "bytes_received": 0,
            "packets_received": 0
        }
        self.active_sources[mount] = source_info
        self.log_event("INFO", "CASTER", f"Source connected for /{mount.upper()} from {client_ip}:{client_port} ({agent})")

        if self.on_session_event:
            self.on_session_event("CONNECT", "SERVER", source_info)

        decoder = self.mountpoint_decoders.get(mount) or RTCMDecoder()
        self.mountpoint_decoders[mount] = decoder

        # Read binary stream in a continuous loop
        try:
            while self.is_running:
                chunk = await reader.read(2048)
                if not chunk:
                    break

                source_info["bytes_received"] += len(chunk)
                # Feed decoder to inspect RTCM3 frames and update metadata
                frames: List[RTCMFrame] = decoder.feed(chunk)
                source_info["packets_received"] += len(frames)

                # Broadcast raw chunk to all subscribed rovers
                buf.broadcast(chunk)

                # Update live stats
                stats = self.mountpoint_stats[mount]
                stats["bytes_received"] += len(chunk)
                stats["packets_received"] += len(frames)
                stats["last_packet_time"] = time.time()
                for f in frames:
                    stats["packet_counts"][f.message_type] = stats["packet_counts"].get(f.message_type, 0) + 1
                    if f.message_type in (1005, 1006) and decoder.last_base_position:
                        stats["base_position"] = decoder.last_base_position

        except Exception as e:
            logger.debug(f"Source stream /{mount.upper()} read ended: {e}")
        finally:
            buf.source_connected = False
            buf.source_ip = None
            if mount in self.active_sources:
                del self.active_sources[mount]
            self.log_event("INFO", "CASTER", f"Source disconnected for /{mount.upper()} ({client_ip})")
            if self.on_session_event:
                self.on_session_event("DISCONNECT", "SERVER", source_info)
            writer.close()
            try:
                await writer.wait_closed()
            except Exception:
                pass

    async def _handle_client_subscription(
        self,
        reader: asyncio.StreamReader,
        writer: asyncio.StreamWriter,
        mountpoint: str,
        headers: Dict[str, str],
        client_ip: str,
        client_port: int
    ):
        """Handles incoming Rover Client subscription and downstream streaming."""
        mount = mountpoint.strip().lstrip('/').lower()

        # Check mountpoint existence
        if mount not in self.stream_buffers:
            writer.write(b"HTTP/1.0 404 Not Found\r\n\r\n")
            await writer.drain()
            writer.close()
            await writer.wait_closed()
            return

        # Authenticate Client: check if auth is required
        username = "anonymous"
        if self.client_auth:
            auth_header = headers.get("authorization", "")
            req_user, req_pass = self._decode_basic_auth(auth_header)
            if not req_user or self.client_auth.get(req_user) != req_pass:
                writer.write(b"HTTP/1.0 401 Unauthorized\r\nWWW-Authenticate: Basic realm=\"NTRIP Caster\"\r\n\r\n")
                await writer.drain()
                writer.close()
                await writer.wait_closed()
                self.log_event("WARNING", "CASTER", f"Rover client rejected for /{mount.upper()} from {client_ip}: Unauthorized")
                return
            username = req_user

        # Success - reply with ICY 200 OK
        writer.write(b"ICY 200 OK\r\n\r\n")
        await writer.drain()

        client_id = f"{client_ip}:{client_port}-{time.time()}"
        agent = headers.get("user-agent", "UnknownRover")
        client_sub = ClientSubscription(client_id, writer, agent, client_ip)

        buf = self.stream_buffers[mount]
        buf.add_client(client_sub)

        client_info = {
            "client_id": client_id,
            "username": username,
            "mountpoint": mount.upper(),
            "client_ip": client_ip,
            "client_port": client_port,
            "user_agent": agent,
            "connected_at": time.time(),
            "bytes_sent": 0,
            "last_gga": None
        }
        self.active_clients[client_id] = client_info
        self.log_event("INFO", "CASTER", f"Rover connected: {username} on /{mount.upper()} ({client_ip}:{client_port})")

        if self.on_session_event:
            self.on_session_event("CONNECT", "CLIENT", client_info)

        # Uplink listener: Rover can send NMEA GGA sentences over this socket
        try:
            while self.is_running and client_sub.is_active:
                line_bytes = await reader.readline()
                if not line_bytes:
                    break
                line = line_bytes.decode('utf-8', errors='ignore').strip()
                if line.startswith('$') and 'GGA' in line:
                    parsed_gga = parse_nmea_gga(line)
                    if parsed_gga:
                        client_info["last_gga"] = parsed_gga
                        self.log_event("INFO", "CASTER", f"Rover {username} GGA: Lat={parsed_gga['latitude']}, Lon={parsed_gga['longitude']}, Fix={parsed_gga['fix_mode']}")
        except Exception as e:
            logger.debug(f"Rover uplink exception for {client_id}: {e}")
        finally:
            buf.remove_client(client_id)
            if client_id in self.active_clients:
                del self.active_clients[client_id]
            self.log_event("INFO", "CASTER", f"Rover disconnected: {username} ({client_ip}:{client_port})")
            if self.on_session_event:
                self.on_session_event("DISCONNECT", "CLIENT", client_info)
            writer.close()
            try:
                await writer.wait_closed()
            except Exception:
                pass

    def get_telemetry_snapshot(self) -> Dict[str, Any]:
        """Generates comprehensive real-time telemetry snapshot for WebSocket & API."""
        uptime = time.time() - self.start_time if self.is_running else 0

        # Calculate bitrates
        mount_list = []
        total_in_bytes = 0
        total_out_bytes = 0

        for mount, stats in self.mountpoint_stats.items():
            buf = self.stream_buffers.get(mount)
            active_clients_count = len(buf.subscribers) if buf else 0
            is_active = buf.source_connected if buf else False
            total_in_bytes += stats["bytes_received"]

            mount_list.append({
                "mount": mount.upper(),
                "status": "STREAMING" if is_active else "IDLE",
                "source_ip": buf.source_ip if buf else None,
                "connected_clients": active_clients_count,
                "total_bytes": stats["bytes_received"],
                "total_packets": stats["packets_received"],
                "last_packet_time": stats["last_packet_time"],
                "base_position": stats["base_position"],
                "packet_distribution": stats["packet_counts"]
            })

        rovers_list = []
        for cid, cinfo in self.active_clients.items():
            gga = cinfo.get("last_gga")
            rovers_list.append({
                "client_id": cid,
                "username": cinfo["username"],
                "mountpoint": cinfo["mountpoint"],
                "ip": cinfo["client_ip"],
                "port": cinfo["client_port"],
                "user_agent": cinfo["user_agent"],
                "connected_at": cinfo["connected_at"],
                "latitude": gga["latitude"] if gga else None,
                "longitude": gga["longitude"] if gga else None,
                "altitude": gga["altitude"] if gga else None,
                "satellites": gga["satellites"] if gga else None,
                "fix_mode": gga["fix_mode"] if gga else "Waiting GGA",
                "fix_quality": gga["fix_quality"] if gga else 0
            })

        return {
            "caster": {
                "status": "ONLINE" if self.is_running else "OFFLINE",
                "uptime_seconds": int(uptime),
                "port": self.port,
                "active_sources": len(self.active_sources),
                "active_clients": len(self.active_clients),
                "total_bytes_in": total_in_bytes
            },
            "mountpoints": mount_list,
            "rovers": rovers_list
        }
