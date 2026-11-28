"""
Real-time WebSocket Telemetry Broadcaster.
Broadcasts 1 Hz comprehensive NTRIP streaming metrics, RTCM message distributions,
Base station and Rover GPS positions, and live event logs to React Dashboard.
"""

import asyncio
import json
import logging
import time
from typing import Set
from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from backend.services.ntrip_manager import ntrip_manager
from backend.services.logger_service import logger_service
from backend.simulator.simulation_runner import simulation_runner

logger = logging.getLogger("api.websocket")

router = APIRouter(tags=["WebSocket"])

class TelemetryBroadcaster:
    def __init__(self):
        self.active_connections: Set[WebSocket] = set()
        self._broadcast_task: Optional[asyncio.Task] = None
        self._prev_bytes_in: int = 0
        self._last_calc_time: float = time.time()
        self.current_in_bps: float = 0.0

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.add(websocket)
        logger.debug(f"Dashboard client connected to WebSocket. Total clients: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        self.active_connections.discard(websocket)
        logger.debug(f"Dashboard client disconnected. Remaining: {len(self.active_connections)}")

    def start_broadcasting(self):
        if not self._broadcast_task or self._broadcast_task.done():
            self._broadcast_task = asyncio.create_task(self._broadcast_loop())

    async def _broadcast_loop(self):
        """1 Hz periodic telemetry broadcast loop."""
        while True:
            try:
                await asyncio.sleep(1.0)
                if not self.active_connections:
                    continue

                # 1. Fetch Caster snapshot
                snapshot = ntrip_manager.caster.get_telemetry_snapshot()

                # Calculate real-time byte rate (bps)
                now = time.time()
                dt = max(now - self._last_calc_time, 0.001)
                total_in = snapshot["caster"]["total_bytes_in"]
                self.current_in_bps = max((total_in - self._prev_bytes_in) * 8.0 / dt, 0.0)
                self._prev_bytes_in = total_in
                self._last_calc_time = now

                snapshot["caster"]["current_bitrate_bps"] = round(self.current_in_bps, 1)

                # 2. Attach Simulator state
                snapshot["simulator"] = {
                    "is_running": simulation_runner.is_running,
                    "mountpoint": simulation_runner.mountpoint,
                    "server_status": simulation_runner.server.status if simulation_runner.server else "STOPPED",
                    "client_status": simulation_runner.client.status if simulation_runner.client else "STOPPED"
                }

                # 3. Attach Recent 5 logs for live HUD
                snapshot["recent_logs"] = logger_service.get_recent_logs(limit=5)

                payload = json.dumps({
                    "type": "TELEMETRY_UPDATE",
                    "timestamp": time.time(),
                    "data": snapshot
                })

                # Broadcast to all connected WebSockets
                stale_conns = []
                for ws in self.active_connections:
                    try:
                        await ws.send_text(payload)
                    except Exception:
                        stale_conns.append(ws)

                for ws in stale_conns:
                    self.active_connections.discard(ws)

            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error(f"Error in telemetry broadcast: {e}")

telemetry_broadcaster = TelemetryBroadcaster()

@router.websocket("/ws/telemetry")
async def websocket_telemetry_endpoint(websocket: WebSocket):
    await telemetry_broadcaster.connect(websocket)
    try:
        while True:
            # Keep-alive receive
            data = await websocket.receive_text()
    except WebSocketDisconnect:
        telemetry_broadcaster.disconnect(websocket)
    except Exception:
        telemetry_broadcaster.disconnect(websocket)
