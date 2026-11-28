from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional, Dict, Any

from backend.services.ntrip_manager import ntrip_manager
from backend.services.auth_service import get_current_admin
from backend.services.logger_service import logger_service
from backend.ntrip.server import NtripServer
from backend.ntrip.client import NtripClient

router = APIRouter(prefix="/control", tags=["NTRIP Controls"])

class ServerStartRequest(BaseModel):
    mountpoint: str = "CAMPUS_BASE"
    password: str = "basepass123"
    source_type: str = "SIMULATOR" # "SIMULATOR", "SERIAL", "TCP"
    serial_port: Optional[str] = None
    serial_baud: int = 115200
    tcp_source_host: Optional[str] = None
    tcp_source_port: Optional[int] = None

class ClientStartRequest(BaseModel):
    mountpoint: str = "CAMPUS_BASE"
    username: str = "admin"
    password: str = "admin123"
    send_nmea: bool = True
    initial_lat: float = 28.6145
    initial_lon: float = 77.2102

@router.post("/server/start")
async def start_ntrip_server(req: ServerStartRequest, admin = Depends(get_current_admin)):
    mount = req.mountpoint.strip().lstrip('/').lower()
    if mount in ntrip_manager.active_servers and ntrip_manager.active_servers[mount].is_running:
        return {"message": f"Server for /{mount.upper()} already running"}

    server = NtripServer(
        caster_host="127.0.0.1",
        caster_port=ntrip_manager.caster.port,
        mountpoint=mount.upper(),
        password=req.password,
        source_type=req.source_type,
        serial_port=req.serial_port,
        serial_baud=req.serial_baud,
        tcp_source_host=req.tcp_source_host,
        tcp_source_port=req.tcp_source_port
    )
    ntrip_manager.active_servers[mount] = server
    await server.start()
    return {"message": f"NTRIP Server started for /{mount.upper()}", "status": server.status}

@router.post("/server/{mountpoint}/stop")
async def stop_ntrip_server(mountpoint: str, admin = Depends(get_current_admin)):
    mount = mountpoint.strip().lstrip('/').lower()
    if mount in ntrip_manager.active_servers:
        await ntrip_manager.active_servers[mount].stop()
        del ntrip_manager.active_servers[mount]
        return {"message": f"NTRIP Server for /{mount.upper()} stopped"}
    raise HTTPException(status_code=404, detail="Server not found")

@router.post("/client/start")
async def start_ntrip_client(req: ClientStartRequest, admin = Depends(get_current_admin)):
    mount = req.mountpoint.strip().lstrip('/').lower()
    client_key = f"{req.username}@{mount}"
    if client_key in ntrip_manager.active_clients and ntrip_manager.active_clients[client_key].is_running:
        return {"message": f"Client {client_key} already running"}

    client = NtripClient(
        caster_host="127.0.0.1",
        caster_port=ntrip_manager.caster.port,
        mountpoint=mount.upper(),
        username=req.username,
        password=req.password,
        send_nmea=req.send_nmea,
        initial_lat=req.initial_lat,
        initial_lon=req.initial_lon
    )
    ntrip_manager.active_clients[client_key] = client
    await client.start()
    return {"message": f"NTRIP Client started for {client_key}", "status": client.status}

@router.post("/client/{client_key}/stop")
async def stop_ntrip_client(client_key: str, admin = Depends(get_current_admin)):
    if client_key in ntrip_manager.active_clients:
        await ntrip_manager.active_clients[client_key].stop()
        del ntrip_manager.active_clients[client_key]
        return {"message": f"Client {client_key} stopped"}
    raise HTTPException(status_code=404, detail="Client not found")

@router.get("/status")
async def get_control_status():
    """Returns overview of internal servers and clients."""
    servers = {k: v.get_status_summary() for k, v in ntrip_manager.active_servers.items()}
    clients = {k: v.get_stats_summary() for k, v in ntrip_manager.active_clients.items()}
    return {
        "servers": servers,
        "clients": clients
    }
