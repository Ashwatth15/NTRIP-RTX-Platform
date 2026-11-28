from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Optional

from backend.simulator.simulation_runner import simulation_runner
from backend.services.auth_service import get_current_admin
from backend.services.logger_service import logger_service

router = APIRouter(prefix="/simulator", tags=["Simulator"])

class SimStartRequest(BaseModel):
    base_lat: float = 28.6139
    base_lon: float = 77.2090
    base_alt: float = 215.0
    mountpoint: str = "CAMPUS_BASE"

@router.get("/status")
async def get_simulator_status():
    return {
        "is_running": simulation_runner.is_running,
        "mountpoint": simulation_runner.mountpoint,
        "base_coordinates": {
            "latitude": simulation_runner.base_lat,
            "longitude": simulation_runner.base_lon,
            "altitude": simulation_runner.base_alt
        },
        "server_status": simulation_runner.server.status if simulation_runner.server else "STOPPED",
        "client_status": simulation_runner.client.status if simulation_runner.client else "STOPPED"
    }

@router.post("/start")
async def start_simulator(req: Optional[SimStartRequest] = None, admin = Depends(get_current_admin)):
    if simulation_runner.is_running:
        return {"message": "Simulation is already active", "is_running": True}

    if req:
        simulation_runner.base_lat = req.base_lat
        simulation_runner.base_lon = req.base_lon
        simulation_runner.base_alt = req.base_alt
        simulation_runner.mountpoint = req.mountpoint

    await simulation_runner.start()
    return {"message": "RTCM3 Multi-GNSS Simulator started", "is_running": True}

@router.post("/stop")
async def stop_simulator(admin = Depends(get_current_admin)):
    if not simulation_runner.is_running:
        return {"message": "Simulation is not active", "is_running": False}

    await simulation_runner.stop()
    return {"message": "RTCM3 Multi-GNSS Simulator stopped", "is_running": False}
