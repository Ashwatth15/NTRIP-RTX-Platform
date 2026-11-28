"""
Phase 1 Unit & Integration Tests:
- RTCM3 frame encoding & CRC-24Q validation
- RTCM 1005 ARP coordinate decoding & ECEF to WGS84 conversion
- NMEA GGA parser & checksum
- Sourcetable generation & parsing
- Async NTRIP Caster TCP server & Sourcetable request
"""

import pytest
import asyncio
from backend.ntrip.rtcm_decoder import (
    calculate_crc24q,
    build_rtcm_frame,
    build_rtcm_1005,
    build_mock_msm4,
    RTCMDecoder,
    ecef_to_wgs84,
    wgs84_to_ecef
)
from backend.ntrip.nmea_parser import parse_nmea_gga, format_nmea_gga
from backend.ntrip.sourcetable import Sourcetable, MountpointEntry, parse_sourcetable_text
from backend.ntrip.caster import NtripCaster

def test_rtcm_crc_and_decoder():
    """Verifies that RTCM frames are correctly built and decoded."""
    # 1. Build a 1005 frame for New Delhi (Lat: 28.6139, Lon: 77.2090, Alt: 215.0)
    target_lat = 28.6139
    target_lon = 77.2090
    target_alt = 215.0

    frame_bytes = build_rtcm_1005(1234, target_lat, target_lon, target_alt)
    assert len(frame_bytes) > 6
    assert frame_bytes[0] == 0xD3

    # 2. Feed into decoder
    decoder = RTCMDecoder()
    frames = decoder.feed(frame_bytes)

    assert len(frames) == 1
    frame = frames[0]
    assert frame.message_type == 1005
    assert frame.metadata["station_id"] == 1234
    assert abs(frame.metadata["latitude"] - target_lat) < 0.0001
    assert abs(frame.metadata["longitude"] - target_lon) < 0.0001
    assert abs(frame.metadata["altitude"] - target_alt) < 0.1

def test_rtcm_msm4_frames():
    """Verifies that MSM4 frames (1074, 1084, 1094, 1124) are recognized."""
    decoder = RTCMDecoder()
    for msg_id in [1074, 1084, 1094, 1124]:
        raw = build_mock_msm4(msg_id, 100, 8)
        frames = decoder.feed(raw)
        assert len(frames) == 1
        assert frames[0].message_type == msg_id

def test_nmea_gga_parsing():
    """Verifies parsing of NMEA GGA sentences."""
    sentence = "$GNGGA,071422.00,2836.8123,N,07712.5432,E,4,18,0.8,215.4,M,-35.0,M,,*50\r\n"
    # Test generated string
    gen = format_nmea_gga(28.6135, 77.2091, 215.4, fix_quality=4, satellites=18)
    parsed = parse_nmea_gga(gen)
    assert parsed is not None
    assert parsed["fix_quality"] == 4
    assert parsed["satellites"] == 18
    assert abs(parsed["latitude"] - 28.6135) < 0.001
    assert abs(parsed["longitude"] - 77.2091) < 0.001

def test_sourcetable():
    """Verifies Sourcetable generation and parsing."""
    st = Sourcetable(caster_host="127.0.0.1", caster_port=2101)
    entry = MountpointEntry(
        mountpoint="CAMPUS01",
        identifier="DelhiStation",
        format_type="RTCM 3.3",
        latitude=28.61,
        longitude=77.20
    )
    st.add_mountpoint(entry)
    text = st.generate_sourcetable_text()
    assert "STR;CAMPUS01;DelhiStation;RTCM 3.3" in text
    assert "ENDSOURCETABLE" in text

    parsed = parse_sourcetable_text(text)
    assert len(parsed) == 1
    assert parsed[0]["mountpoint"] == "CAMPUS01"

@pytest.mark.asyncio
async def test_caster_tcp_sourcetable():
    """Verifies Caster TCP server startup and Sourcetable response over loopback."""
    caster = NtripCaster(host="127.0.0.1", port=2109)
    caster.register_mountpoint("TEST01", "secret123")
    await caster.start()

    try:
        reader, writer = await asyncio.open_connection("127.0.0.1", 2109)
        writer.write(b"GET / HTTP/1.1\r\nHost: 127.0.0.1\r\n\r\n")
        await writer.drain()

        response = await reader.read(4096)
        resp_text = response.decode("utf-8", errors="ignore")
        assert "SOURCETABLE 200 OK" in resp_text
        assert "STR;TEST01;" in resp_text
        assert "ENDSOURCETABLE" in resp_text

        writer.close()
        await writer.wait_closed()
    finally:
        await caster.stop()
