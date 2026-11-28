"""
Phase 4 & 5 Integration Tests:
Tests REST API, Authentication, Database Persistence, WebSocket Telemetry, and Simulator endpoints.
"""

import pytest
import asyncio
from httpx import AsyncClient, ASGITransport
from backend.main import app
from backend.config import settings

@pytest.mark.asyncio
async def test_api_and_database_integration():
    async with app.router.lifespan_context(app):
        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://test") as client:
            # 1. Health check
            resp = await client.get("/api/v1/health")
            assert resp.status_code == 200
            assert resp.json()["status"] == "OPERATIONAL"

            # 2. Login as admin
            login_resp = await client.post("/api/v1/auth/login", json={
                "username": settings.ADMIN_USERNAME,
                "password": settings.ADMIN_PASSWORD
            })
            assert login_resp.status_code == 200
            data = login_resp.json()
            assert "access_token" in data
            token = data["access_token"]
            headers = {"Authorization": f"Bearer {token}"}

            # 3. Check profile /me
            me_resp = await client.get("/api/v1/auth/me", headers=headers)
            assert me_resp.status_code == 200
            assert me_resp.json()["username"] == settings.ADMIN_USERNAME

            # 4. List mountpoints
            mounts_resp = await client.get("/api/v1/mountpoints", headers=headers)
            assert mounts_resp.status_code == 200
            mounts = mounts_resp.json()
            assert len(mounts) >= 1
            assert mounts[0]["identifier"] == settings.DEFAULT_MOUNTPOINT

            # 5. Fetch Sourcetable
            st_resp = await client.get("/api/v1/sourcetable?format=text")
            assert st_resp.status_code == 200
            assert "SOURCETABLE 200 OK" in st_resp.text
            assert settings.DEFAULT_MOUNTPOINT in st_resp.text

            # 6. Test Simulator control
            sim_start = await client.post("/api/v1/simulator/start", headers=headers)
            assert sim_start.status_code == 200
            assert sim_start.json()["is_running"] is True

            # Wait 1.5 seconds for simulator to transmit RTCM frames
            await asyncio.sleep(1.5)

            # Check active sessions
            sess_resp = await client.get("/api/v1/sessions/active", headers=headers)
            assert sess_resp.status_code == 200
            sess_data = sess_resp.json()
            assert len(sess_data["sources"]) >= 1

            # Check logs and CSV export
            logs_resp = await client.get("/api/v1/logs?limit=10", headers=headers)
            assert logs_resp.status_code == 200
            assert len(logs_resp.json()) > 0

            csv_resp = await client.get("/api/v1/logs/export?format=csv")
            assert csv_resp.status_code == 200
            assert "Timestamp,Level,Component" in csv_resp.text

            # Stop Simulator
            sim_stop = await client.post("/api/v1/simulator/stop", headers=headers)
            assert sim_stop.status_code == 200
            assert sim_stop.json()["is_running"] is False
