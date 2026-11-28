from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from backend.database import get_db
from backend.models.session import ConnectionSession
from backend.models.user import User
from backend.services.auth_service import get_current_user, get_current_admin
from backend.services.ntrip_manager import ntrip_manager

router = APIRouter(prefix="/sessions", tags=["Sessions"])

@router.get("/active")
async def get_active_sessions():
    """Returns real-time active Server sources and Rover clients."""
    telemetry = ntrip_manager.caster.get_telemetry_snapshot()
    return {
        "sources": list(ntrip_manager.caster.active_sources.values()),
        "rovers": telemetry["rovers"]
    }

@router.get("/history")
async def get_session_history(
    limit: int = 50,
    session_type: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """Retrieves past connection sessions from database."""
    query = select(ConnectionSession)
    if session_type:
        query = query.where(ConnectionSession.session_type == session_type.upper())
    query = query.order_by(ConnectionSession.id.desc()).limit(limit)

    res = await db.execute(query)
    sessions = res.scalars().all()

    return [
        {
            "id": s.id,
            "session_type": s.session_type,
            "mountpoint": s.mountpoint,
            "username": s.username,
            "client_ip": s.client_ip,
            "client_port": s.client_port,
            "user_agent": s.user_agent,
            "connected_at": s.connected_at.isoformat() if s.connected_at else None,
            "disconnected_at": s.disconnected_at.isoformat() if s.disconnected_at else None,
            "bytes_transferred": s.bytes_transferred,
            "packets_transferred": s.packets_transferred,
            "last_known_lat": s.last_known_lat,
            "last_known_lon": s.last_known_lon,
            "disconnect_reason": s.disconnect_reason
        }
        for s in sessions
    ]

@router.post("/{client_id}/disconnect")
async def disconnect_session(client_id: str, admin: User = Depends(get_current_admin)):
    """Forcefully disconnects an active rover client."""
    for buf in ntrip_manager.caster.stream_buffers.values():
        if client_id in buf.subscribers:
            buf.remove_client(client_id)
            return {"message": f"Client {client_id} disconnected"}
    raise HTTPException(status_code=404, detail="Session not found or already closed")
