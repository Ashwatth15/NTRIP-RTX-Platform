"""
Phase 7 Final Comprehensive End-to-End System Test:
Verifies the complete data pipeline:
RTCM Source Generator
  -> NTRIP Server
    -> NTRIP Caster
      -> NTRIP Client
        -> Rover Simulator & NMEA GGA
          -> Telemetry Event Bus
            -> REST API & Database
              -> Time-Tagged Audit Logs & CSV Export
"""

import pytest
import asyncio
from httpx import AsyncClient, ASGITransport
from backend.main import app
from backend.config import settings
from backend.services.ntrip_manager import ntrip_manager

@pytest.mark.asyncio
async def test_complete_end_to_end_system():
    async with app.router.lifespan_context(app):
        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://test") as client:
            # 1. Authenticate as Admin
            login_resp = await client.post("/api/v1/auth/login", json={
                "username": settings.ADMIN_USERNAME,
                "password": settings.ADMIN_PASSWORD
            })
            assert login_resp.status_code == 200
            token = login_resp.json()["access_token"]
            headers = {"Authorization": f"Bearer {token}"}

            # 2. Check initial Caster telemetry snapshot
            snap = ntrip_manager.caster.get_telemetry_snapshot()
            assert snap["caster"]["status"] == "ONLINE"
            assert snap["caster"]["port"] == settings.NTRIP_CASTER_PORT

            # 3. Start Multi-Constellation RTCM3 Simulator
            sim_res = await client.post("/api/v1/simulator/start", headers=headers)
            assert sim_res.status_code == 200
            assert sim_res.json()["is_running"] is True

            # 4. Allow multi-packet transmission & NMEA GGA feedback to stream
            await asyncio.sleep(2.5)

            # 5. Verify Caster received and demuxed RTCM packets
            snap_after = ntrip_manager.caster.get_telemetry_snapshot()
            assert snap_after["caster"]["active_sources"] >= 1
            assert snap_after["caster"]["active_clients"] >= 1
            assert snap_after["caster"]["total_bytes_in"] > 0

            # Verify mountpoint status & packet breakdown
            mount = snap_after["mountpoints"][0]
            assert mount["status"] == "STREAMING"
            assert mount["total_packets"] > 0
            assert mount["base_position"]["lat"] is not None

            # Verify that multi-GNSS messages were recorded (1005, 1074, 1084, 1094, 1124)
            pkts = mount["packet_distribution"]
            assert 1005 in pkts
            assert 1074 in pkts
            assert 1084 in pkts
            assert 1094 in pkts
            assert 1124 in pkts

            # 6. Verify Rover location from NMEA GGA feedback
            rovers = snap_after["rovers"]
            assert len(rovers) >= 1
            rover = rovers[0]
            assert rover["username"] == "admin"
            assert rover["latitude"] is not None
            assert rover["longitude"] is not None
            assert rover["fix_quality"] == 4 # RTK Fixed
            assert rover["satellites"] == 18

            # 7. Check Active Sessions API
            sess_res = await client.get("/api/v1/sessions/active", headers=headers)
            assert sess_res.status_code == 200
            sess_data = sess_res.json()
            assert len(sess_data["sources"]) >= 1
            assert len(sess_data["rovers"]) >= 1

            # 8. Check Time-Tagged Event Logs API
            logs_res = await client.get("/api/v1/logs?limit=50", headers=headers)
            assert logs_res.status_code == 200
            logs = logs_res.json()
            assert len(logs) > 0
            log_components = {l["component"] for l in logs}
            assert "CASTER" in log_components or "SERVER" in log_components

            # 9. Verify CSV Export
            csv_res = await client.get("/api/v1/logs/export?format=csv")
            assert csv_res.status_code == 200
            assert "Timestamp,Level,Component,Mountpoint,Message" in csv_res.text

            # 10. Verify JSON Export
            json_res = await client.get("/api/v1/logs/export?format=json")
            assert json_res.status_code == 200
            assert json_res.headers["content-type"] == "application/json"

            # 11. Gracefully Stop Simulator
            stop_res = await client.post("/api/v1/simulator/stop", headers=headers)
            assert stop_res.status_code == 200
            assert stop_res.json()["is_running"] is False
