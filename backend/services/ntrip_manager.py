"""
NTRIP System Coordinator & Life-cycle Manager.
Bridges NTRIP Caster, Server, Client, Database persistence, and Telemetry bus.
"""

import asyncio
import logging
from typing import Optional, Dict, Any
from sqlalchemy.future import select
from datetime import datetime, timezone

from backend.config import settings
from backend.database import AsyncSessionLocal, Base, engine
from backend.models.user import User
from backend.models.mountpoint import Mountpoint
from backend.models.session import ConnectionSession
from backend.services.auth_service import hash_password
from backend.services.logger_service import logger_service
from backend.ntrip.caster import NtripCaster
from backend.ntrip.server import NtripServer
from backend.ntrip.client import NtripClient

logger = logging.getLogger("ntrip.manager")

class NtripManager:
    def __init__(self):
        self.caster = NtripCaster(
            host=settings.NTRIP_CASTER_HOST,
            port=settings.NTRIP_CASTER_PORT,
            identifier=settings.NTRIP_CASTER_IDENTIFIER,
            operator=settings.NTRIP_OPERATOR,
            country=settings.NTRIP_COUNTRY
        )
        # Server instances (e.g. for default mountpoint or active hardware servers)
        self.active_servers: Dict[str, NtripServer] = {}
        # Client instances (e.g. for rover sessions)
        self.active_clients: Dict[str, NtripClient] = {}

        # Simulator state handle
        self.simulator_running = False
        self._sim_task: Optional[asyncio.Task] = None

    async def initialize_and_start(self):
        """Initializes database tables, loads default seeds, and starts NTRIP Caster."""
        # 1. Create database schema
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

        # 2. Seed default admin and mountpoint if empty
        async with AsyncSessionLocal() as session:
            admin_res = await session.execute(select(User).where(User.username == settings.ADMIN_USERNAME))
            admin = admin_res.scalar_one_or_none()
            if not admin:
                new_admin = User(
                    username=settings.ADMIN_USERNAME,
                    password_hash=hash_password(settings.ADMIN_PASSWORD),
                    role="admin"
                )
                session.add(new_admin)
                await session.commit()
                logger_service.add_log("INFO", "AUTH", f"Created default admin user '{settings.ADMIN_USERNAME}'")

            # Load all users into Caster client authentication
            users_res = await session.execute(select(User))
            all_users = users_res.scalars().all()
            for u in all_users:
                # For NTRIP basic auth matching
                if u.username == settings.ADMIN_USERNAME:
                    self.caster.add_client_credentials(u.username, settings.ADMIN_PASSWORD)

            # Check mountpoints
            mount_res = await session.execute(select(Mountpoint).where(Mountpoint.is_active == True))
            mounts = mount_res.scalars().all()
            if not mounts:
                default_mount = Mountpoint(
                    identifier=settings.DEFAULT_MOUNTPOINT,
                    mount_password=settings.DEFAULT_MOUNT_PASS,
                    format_type="RTCM 3.3",
                    format_details="1005(1),1074(1),1084(1),1094(1),1124(1)",
                    latitude=28.6139,
                    longitude=77.2090,
                    altitude=215.0
                )
                session.add(default_mount)
                await session.commit()
                mounts = [default_mount]
                logger_service.add_log("INFO", "CASTER", f"Created default mountpoint /{settings.DEFAULT_MOUNTPOINT}")

            # Register mountpoints into Caster
            for m in mounts:
                self.caster.register_mountpoint(
                    mountpoint=m.identifier,
                    password=m.mount_password,
                    format_type=m.format_type,
                    latitude=m.latitude,
                    longitude=m.longitude
                )

        # 3. Wire Caster event callbacks
        self.caster.on_log_event = self._on_caster_log
        self.caster.on_session_event = self._on_session_event

        # 4. Start Logger DB persistence worker
        logger_service.start()

        # 5. Start Caster TCP daemon
        await self.caster.start()
        logger_service.add_log("INFO", "CASTER", f"NTRIP Caster started on port {settings.NTRIP_CASTER_PORT}")

    def _on_caster_log(self, level: str, component: str, message: str, meta: Dict[str, Any]):
        logger_service.add_log(level, component, message, meta.get("mountpoint"), meta)

    def _on_session_event(self, action: str, session_type: str, info: Dict[str, Any]):
        """Persists connection/disconnection events into DB session records."""
        asyncio.create_task(self._persist_session_event(action, session_type, info))

    async def _persist_session_event(self, action: str, session_type: str, info: Dict[str, Any]):
        try:
            async with AsyncSessionLocal() as session:
                if action == "CONNECT":
                    new_session = ConnectionSession(
                        session_type=session_type,
                        mountpoint=info.get("mountpoint", "UNKNOWN"),
                        username=info.get("username", "source" if session_type == "SERVER" else "rover"),
                        client_ip=info.get("client_ip", "0.0.0.0"),
                        client_port=info.get("client_port", 0),
                        user_agent=info.get("user_agent", "unknown"),
                        connected_at=datetime.now(timezone.utc)
                    )
                    session.add(new_session)
                    await session.commit()
                elif action == "DISCONNECT":
                    # Mark recent session as disconnected
                    res = await session.execute(
                        select(ConnectionSession)
                        .where(
                            ConnectionSession.session_type == session_type,
                            ConnectionSession.mountpoint == info.get("mountpoint"),
                            ConnectionSession.client_ip == info.get("client_ip"),
                            ConnectionSession.disconnected_at == None
                        )
                        .order_by(ConnectionSession.id.desc())
                        .limit(1)
                    )
                    sess_rec = res.scalar_one_or_none()
                    if sess_rec:
                        sess_rec.disconnected_at = datetime.now(timezone.utc)
                        sess_rec.bytes_transferred = info.get("bytes_received") or info.get("bytes_sent") or 0
                        sess_rec.packets_transferred = info.get("packets_received") or 0
                        if info.get("last_gga"):
                            sess_rec.last_known_lat = info["last_gga"].get("latitude")
                            sess_rec.last_known_lon = info["last_gga"].get("longitude")
                        await session.commit()
        except Exception as e:
            logger.error(f"Error persisting session event: {e}")

    async def stop(self):
        """Stops all running services."""
        if self._sim_task and not self._sim_task.done():
            self._sim_task.cancel()
        for s in self.active_servers.values():
            await s.stop()
        for c in self.active_clients.values():
            await c.stop()
        await self.caster.stop()
        logger_service.stop()

# Global coordinator instance
ntrip_manager = NtripManager()
