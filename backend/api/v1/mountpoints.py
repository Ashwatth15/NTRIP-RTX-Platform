from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database import get_db
from backend.models.mountpoint import Mountpoint
from backend.models.user import User
from backend.services.auth_service import get_current_user, get_current_admin
from backend.services.ntrip_manager import ntrip_manager
from backend.services.logger_service import logger_service

router = APIRouter(prefix="/mountpoints", tags=["Mountpoints"])

class MountpointCreate(BaseModel):
    identifier: str
    mount_password: str
    format_type: str = "RTCM 3.3"
    format_details: str = "1005(1),1074(1),1084(1),1094(1),1124(1)"
    carrier: int = 2
    nav_system: str = "GPS+GLO+GAL+BDS"
    country: str = "IND"
    latitude: float = 28.6139
    longitude: float = 77.2090
    altitude: float = 215.0

@router.get("")
@router.get("/")
async def list_mountpoints(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Mountpoint).where(Mountpoint.is_active == True))
    mounts = result.scalars().all()

    out = []
    for m in mounts:
        key = m.identifier.lower()
        stats = ntrip_manager.caster.mountpoint_stats.get(key, {})
        buf = ntrip_manager.caster.stream_buffers.get(key)
        is_streaming = buf.source_connected if buf else False
        clients_count = len(buf.subscribers) if buf else 0

        out.append({
            "id": m.id,
            "identifier": m.identifier,
            "format": m.format_type,
            "format_details": m.format_details,
            "carrier": m.carrier,
            "nav_system": m.nav_system,
            "country": m.country,
            "latitude": stats.get("base_position", {}).get("lat", m.latitude),
            "longitude": stats.get("base_position", {}).get("lon", m.longitude),
            "altitude": stats.get("base_position", {}).get("alt", m.altitude),
            "is_streaming": is_streaming,
            "source_ip": buf.source_ip if buf else None,
            "connected_clients": clients_count,
            "total_bytes": stats.get("bytes_received", 0),
            "total_packets": stats.get("packets_received", 0),
            "packet_counts": stats.get("packet_counts", {})
        })
    return out

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_mountpoint(
    req: MountpointCreate,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    identifier_clean = req.identifier.strip().lstrip('/').upper()
    existing = await db.execute(select(Mountpoint).where(Mountpoint.identifier == identifier_clean))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Mountpoint already exists")

    new_m = Mountpoint(
        identifier=identifier_clean,
        mount_password=req.mount_password,
        format_type=req.format_type,
        format_details=req.format_details,
        carrier=req.carrier,
        nav_system=req.nav_system,
        country=req.country,
        latitude=req.latitude,
        longitude=req.longitude,
        altitude=req.altitude
    )
    db.add(new_m)
    await db.commit()
    await db.refresh(new_m)

    # Dynamically register in running Caster
    ntrip_manager.caster.register_mountpoint(
        mountpoint=identifier_clean,
        password=req.mount_password,
        format_type=req.format_type,
        latitude=req.latitude,
        longitude=req.longitude
    )

    logger_service.add_log("INFO", "CASTER", f"Admin created mountpoint /{identifier_clean}")
    return {"id": new_m.id, "identifier": new_m.identifier, "message": "Mountpoint registered successfully"}

@router.delete("/{mount_id}")
async def delete_mountpoint(
    mount_id: int,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    result = await db.execute(select(Mountpoint).where(Mountpoint.id == mount_id))
    m = result.scalar_one_or_none()
    if not m:
        raise HTTPException(status_code=404, detail="Mountpoint not found")

    m.is_active = False
    await db.commit()

    # Deregister from Caster
    ntrip_manager.caster.sourcetable.remove_mountpoint(m.identifier)
    buf = ntrip_manager.caster.stream_buffers.get(m.identifier.lower())
    if buf:
        buf.close_all()

    logger_service.add_log("INFO", "CASTER", f"Admin deactivated mountpoint /{m.identifier}")
    return {"message": f"Mountpoint {m.identifier} deactivated"}
