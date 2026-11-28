"""
Phase 2 & 3 Integration Test:
End-to-End verification of:
RTCM Source -> NTRIP Server -> NTRIP Caster -> NTRIP Client -> NMEA GGA Feedback
"""

import pytest
import asyncio
from backend.ntrip.caster import NtripCaster
from backend.ntrip.server import NtripServer
from backend.ntrip.client import NtripClient
from backend.ntrip.rtcm_decoder import build_rtcm_1005, build_mock_msm4

@pytest.mark.asyncio
async def test_end_to_end_ntrip_streaming():
    # 1. Start Caster on port 2110
    caster = NtripCaster(host="127.0.0.1", port=2110, identifier="TestCaster")
    caster.register_mountpoint("CAMPUS_RTK", "basepass123", latitude=28.6139, longitude=77.2090)
    caster.add_client_credentials("student1", "roverpass")
    await caster.start()

    # 2. Start NTRIP Server
    server = NtripServer(
        caster_host="127.0.0.1",
        caster_port=2110,
        mountpoint="CAMPUS_RTK",
        password="basepass123",
        source_type="SIMULATOR"
    )
    await server.start()

    # 3. Start NTRIP Client
    received_frames = []
    client = NtripClient(
        caster_host="127.0.0.1",
        caster_port=2110,
        mountpoint="CAMPUS_RTK",
        username="student1",
        password="roverpass",
        send_nmea=True,
        nmea_interval=0.5,
        initial_lat=28.6150,
        initial_lon=77.2110
    )
    client.on_frame_received = lambda frame: received_frames.append(frame)
    await client.start()

    try:
        # Wait for connections to establish
        for _ in range(30):
            if server.status == "CONNECTED" and client.status == "CONNECTED":
                break
            await asyncio.sleep(0.1)

        assert server.status == "CONNECTED", f"Server status is {server.status}"
        assert client.status == "CONNECTED", f"Client status is {client.status}"

        # 4. Push RTCM 1005 and MSM4 packets from Server
        p1005 = build_rtcm_1005(42, 28.6139, 77.2090, 215.0)
        p1074 = build_mock_msm4(1074, 42, 8)

        server.push_rtcm_data(p1005)
        server.push_rtcm_data(p1074)

        # Wait for client to receive
        for _ in range(30):
            if len(received_frames) >= 2:
                break
            await asyncio.sleep(0.1)

        assert len(received_frames) >= 2, f"Client received {len(received_frames)} frames"
        msg_types = [f.message_type for f in received_frames]
        assert 1005 in msg_types
        assert 1074 in msg_types

        # 5. Check Caster telemetry and GGA feedback
        await asyncio.sleep(0.8) # Wait for client NMEA feedback loop
        snapshot = caster.get_telemetry_snapshot()
        assert snapshot["caster"]["active_sources"] == 1
        assert snapshot["caster"]["active_clients"] == 1

        # Check rover coordinates recorded by Caster
        assert len(snapshot["rovers"]) == 1
        rover = snapshot["rovers"][0]
        assert rover["username"] == "student1"
        assert rover["latitude"] is not None
        assert abs(rover["latitude"] - 28.6150) < 0.001

    finally:
        await client.stop()
        await server.stop()
        await caster.stop()
