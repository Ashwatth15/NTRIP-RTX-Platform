from fastapi import APIRouter, Response, Query
from backend.services.ntrip_manager import ntrip_manager

router = APIRouter(tags=["Sourcetable"])

@router.get("/sourcetable")
async def get_sourcetable(format: str = Query("text", pattern="^(text|json)$")):
    """Returns Sourcetable in standard NTRIP plain text or parsed JSON structure."""
    if format == "json":
        mounts = [m.to_dict() for m in ntrip_manager.caster.sourcetable.mountpoints.values()]
        return {
            "caster": {
                "host": ntrip_manager.caster.sourcetable.caster_host,
                "port": ntrip_manager.caster.sourcetable.caster_port,
                "identifier": ntrip_manager.caster.sourcetable.caster_identifier
            },
            "streams": mounts
        }
    else:
        text = "SOURCETABLE 200 OK\r\n" + ntrip_manager.caster.sourcetable.generate_sourcetable_text()
        return Response(content=text, media_type="text/plain")
