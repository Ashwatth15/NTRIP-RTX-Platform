"""
Main FastAPI Application Entrypoint.
Initializes REST routes, WebSocket broadcaster, NTRIP Caster TCP Daemon,
and lifecycle management.
"""

from contextlib import asynccontextmanager
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.config import settings
from backend.services.ntrip_manager import ntrip_manager
from backend.api.websocket import telemetry_broadcaster, router as ws_router
from backend.api.v1.auth import router as auth_router
from backend.api.v1.mountpoints import router as mountpoints_router
from backend.api.v1.sessions import router as sessions_router
from backend.api.v1.logs import router as logs_router
from backend.api.v1.sourcetable import router as sourcetable_router
from backend.api.v1.simulator import router as sim_router
from backend.api.v1.control import router as control_router

# Configure root logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("ntrip.main")

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize DB and start NTRIP Caster
    logger.info("Starting NTRIP Ecosystem...")
    await ntrip_manager.initialize_and_start()
    telemetry_broadcaster.start_broadcasting()
    logger.info("NTRIP Ecosystem & Broadcaster fully operational.")
    yield
    # Shutdown: Stop daemons
    logger.info("Shutting down NTRIP Ecosystem...")
    await ntrip_manager.stop()
    logger.info("All services safely terminated.")

app = FastAPI(
    title="NTRIP RTK Correction Streaming Platform",
    description="Academic Major Project: NTRIP Caster, Server and Client for RTK Correction Transmission and Reception",
    version="1.0.0",
    lifespan=lifespan
)

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include REST API Routers
app.include_router(auth_router, prefix="/api/v1")
app.include_router(mountpoints_router, prefix="/api/v1")
app.include_router(sessions_router, prefix="/api/v1")
app.include_router(logs_router, prefix="/api/v1")
app.include_router(sourcetable_router, prefix="/api/v1")
app.include_router(sim_router, prefix="/api/v1")
app.include_router(control_router, prefix="/api/v1")

@app.get("/api/v1/health")
async def health_check():
    return {
        "project": "Development of NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception",
        "status": "OPERATIONAL",
        "caster_tcp_port": settings.NTRIP_CASTER_PORT,
        "docs_url": "/docs"
    }

# Include WebSocket Router
app.include_router(ws_router)

# Mount frontend production build if available
import os
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

frontend_dist = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend", "dist")
if os.path.exists(frontend_dist):
    app.mount("/assets", StaticFiles(directory=os.path.join(frontend_dist, "assets")), name="assets")

    @app.get("/{full_path:path}")
    async def serve_spa(full_path: str):
        file_path = os.path.join(frontend_dist, full_path)
        if os.path.exists(file_path) and os.path.isfile(file_path):
            return FileResponse(file_path)
        return FileResponse(os.path.join(frontend_dist, "index.html"))
else:
    @app.get("/")
    async def root():
        return {
            "project": "Development of NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception",
            "status": "OPERATIONAL",
            "caster_tcp_port": settings.NTRIP_CASTER_PORT,
            "docs_url": "/docs"
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host=settings.API_HOST, port=settings.API_PORT, reload=False)
