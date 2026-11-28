from fastapi import APIRouter, Depends, Query, Response
from typing import Optional
from backend.services.logger_service import logger_service
from backend.services.auth_service import get_current_user

router = APIRouter(prefix="/logs", tags=["Logs"])

@router.get("")
@router.get("/")
async def get_logs(
    component: Optional[str] = Query(None, description="Filter by CASTER, SERVER, CLIENT, AUTH"),
    level: Optional[str] = Query(None, description="Filter by INFO, WARNING, ERROR"),
    limit: int = Query(100, ge=1, le=500)
):
    """Retrieves recent time-tagged event logs from the in-memory buffer."""
    return logger_service.get_recent_logs(component=component, level=level, limit=limit)

@router.get("/export")
async def export_logs(format: str = Query("csv", pattern="^(csv|json)$")):
    """Exports all logs as downloadable CSV or JSON."""
    if format == "csv":
        csv_data = logger_service.export_csv()
        return Response(
            content=csv_data,
            media_type="text/csv",
            headers={"Content-Disposition": "attachment; filename=ntrip_system_logs.csv"}
        )
    else:
        json_data = logger_service.export_json()
        return Response(
            content=json_data,
            media_type="application/json",
            headers={"Content-Disposition": "attachment; filename=ntrip_system_logs.json"}
        )
