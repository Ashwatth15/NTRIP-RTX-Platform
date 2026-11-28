"""
RTCM 3.x Binary Frame Decoder and CRC-24Q Validator.
Handles RTCM 3.x frame framing (Preamble 0xD3), packet boundary synchronization,
CRC-24Q checksum validation, and message parsing (including Message 1005/1006 ARP
coordinate decoding and ECEF to WGS84 Geodetic conversion).
"""

import math
from typing import Optional, Tuple, List, Dict, Any

# CRC-24Q Polynomial: 0x1864CFB (Qualcomm CRC)
CRC24Q_POLY = 0x1864CFB

def generate_crc24q_table() -> List[int]:
    """Precomputes lookup table for fast CRC-24Q calculations."""
    table = []
    for i in range(256):
        crc = i << 16
        for _ in range(8):
            crc <<= 1
            if crc & 0x1000000:
                crc ^= CRC24Q_POLY
        table.append(crc & 0xFFFFFF)
    return table

CRC24Q_TABLE = generate_crc24q_table()

def calculate_crc24q(data: bytes) -> int:
    """Calculates 24-bit Qualcomm CRC over provided byte slice."""
    crc = 0
    for byte in data:
        idx = ((crc >> 16) ^ byte) & 0xFF
        crc = ((crc << 8) & 0xFFFFFF) ^ CRC24Q_TABLE[idx]
    return crc & 0xFFFFFF

def ecef_to_wgs84(x: float, y: float, z: float) -> Tuple[float, float, float]:
    """
    Converts Earth-Centered Earth-Fixed (ECEF) coordinates in meters
    to WGS-84 Geodetic Coordinates (Latitude deg, Longitude deg, Altitude meters).
    Uses Bowring's closed-form algorithm.
    """
    if x == 0 and y == 0 and z == 0:
        return 0.0, 0.0, 0.0

    # WGS-84 ellipsoid constants
    a = 6378137.0          # Semi-major axis
    f = 1.0 / 298.257223563 # Flattening
    b = a * (1.0 - f)      # Semi-minor axis (~6356752.3142 m)
    e2 = (a**2 - b**2) / (a**2) # First eccentricity squared
    ep2 = (a**2 - b**2) / (b**2) # Second eccentricity squared

    p = math.sqrt(x**2 + y**2)
    if p == 0:
        lat = 90.0 if z > 0 else -90.0
        lon = 0.0
        alt = abs(z) - b
        return lat, lon, alt

    theta = math.atan2(z * a, p * b)
    lat_rad = math.atan2(
        z + ep2 * b * (math.sin(theta)**3),
        p - e2 * a * (math.cos(theta)**3)
    )
    lon_rad = math.atan2(y, x)

    sin_lat = math.sin(lat_rad)
    N = a / math.sqrt(1.0 - e2 * (sin_lat**2))
    alt = (p / math.cos(lat_rad)) - N

    return math.degrees(lat_rad), math.degrees(lon_rad), alt

def wgs84_to_ecef(lat_deg: float, lon_deg: float, alt_m: float) -> Tuple[float, float, float]:
    """
    Converts WGS-84 Geodetic coordinates (Lat, Lon, Alt) to ECEF (X, Y, Z meters).
    Used by simulator and base station generators.
    """
    a = 6378137.0
    f = 1.0 / 298.257223563
    e2 = 2 * f - f**2

    lat_rad = math.radians(lat_deg)
    lon_rad = math.radians(lon_deg)

    sin_lat = math.sin(lat_rad)
    cos_lat = math.cos(lat_rad)
    sin_lon = math.sin(lon_rad)
    cos_lon = math.cos(lon_rad)

    N = a / math.sqrt(1.0 - e2 * (sin_lat**2))

    x = (N + alt_m) * cos_lat * cos_lon
    y = (N + alt_m) * cos_lat * sin_lon
    z = (N * (1.0 - e2) + alt_m) * sin_lat

    return x, y, z

class BitReader:
    """Helper class to read arbitrary bit-width fields from a byte buffer."""
    def __init__(self, data: bytes):
        self.data = data
        self.bit_offset = 0

    def read_bits(self, num_bits: int) -> int:
        val = 0
        for _ in range(num_bits):
            byte_idx = self.bit_offset >> 3
            bit_in_byte = 7 - (self.bit_offset & 7)
            if byte_idx < len(self.data):
                bit = (self.data[byte_idx] >> bit_in_byte) & 1
                val = (val << 1) | bit
            else:
                val = val << 1
            self.bit_offset += 1
        return val

    def read_signed_bits(self, num_bits: int) -> int:
        val = self.read_bits(num_bits)
        if val & (1 << (num_bits - 1)):
            val -= (1 << num_bits)
        return val

class BitWriter:
    """Helper class to pack arbitrary bit-width fields into a byte buffer."""
    def __init__(self):
        self.bits: List[int] = []

    def write_bits(self, val: int, num_bits: int):
        if val < 0:
            val = (1 << num_bits) + val
        for i in range(num_bits - 1, -1, -1):
            self.bits.append((val >> i) & 1)

    def to_bytes(self) -> bytes:
        out = bytearray()
        for i in range(0, len(self.bits), 8):
            chunk = self.bits[i:i+8]
            byte_val = 0
            for bit in chunk:
                byte_val = (byte_val << 1) | bit
            if len(chunk) < 8:
                byte_val <<= (8 - len(chunk))
            out.append(byte_val)
        return bytes(out)

class RTCMFrame:
    """Represents a validated RTCM 3.x frame."""
    def __init__(self, raw_bytes: bytes, message_type: int, payload_length: int, payload: bytes):
        self.raw_bytes = raw_bytes
        self.message_type = message_type
        self.payload_length = payload_length
        self.payload = payload
        self.is_valid_crc = True
        self.metadata: Dict[str, Any] = {}

    def __repr__(self) -> str:
        return f"<RTCMFrame Type={self.message_type} Len={self.payload_length} TotalBytes={len(self.raw_bytes)}>"

class RTCMDecoder:
    """
    Stream-oriented RTCM 3.x frame decoder.
    Buffers incoming raw TCP/Serial chunks, extracts valid frames,
    and strips noise or corrupted data.
    """
    def __init__(self):
        self._buffer = bytearray()
        self.total_bytes_received = 0
        self.total_frames_decoded = 0
        self.total_crc_errors = 0
        self.message_counts: Dict[int, int] = {}
        self.last_base_position: Optional[Dict[str, float]] = None

    def feed(self, chunk: bytes) -> List[RTCMFrame]:
        """Feeds incoming chunk and returns any complete, validated frames."""
        self.total_bytes_received += len(chunk)
        self._buffer.extend(chunk)
        frames: List[RTCMFrame] = []

        while len(self._buffer) >= 6: # Minimum frame is 3 header + 0 payload + 3 CRC = 6 bytes
            # 1. Search for preamble 0xD3
            if self._buffer[0] != 0xD3:
                # Discard until preamble
                preamble_idx = self._buffer.find(b'\xd3')
                if preamble_idx == -1:
                    self._buffer.clear()
                    break
                del self._buffer[:preamble_idx]
                if len(self._buffer) < 6:
                    break

            # 2. Extract 10-bit payload length
            # Header byte 0: 0xD3
            # Header byte 1: 6 reserved bits (must be 0) + top 2 bits of length
            # Header byte 2: lower 8 bits of length
            reserved_bits = (self._buffer[1] >> 2) & 0x3F
            payload_len = ((self._buffer[1] & 0x03) << 8) | self._buffer[2]

            total_frame_len = 3 + payload_len + 3

            # If payload length exceeds RTCM 3 max (1023 bytes) or invalid reserved bits, discard faulty 0xD3 byte
            if payload_len > 1023 or reserved_bits != 0:
                del self._buffer[0]
                continue

            # Need more bytes for complete frame
            if len(self._buffer) < total_frame_len:
                break

            # 3. Extract candidate frame and verify CRC-24Q
            candidate = bytes(self._buffer[:total_frame_len])
            header_and_payload = candidate[:-3]
            expected_crc = (candidate[-3] << 16) | (candidate[-2] << 8) | candidate[-1]
            calculated_crc = calculate_crc24q(header_and_payload)

            if expected_crc != calculated_crc:
                # CRC failure - preamble might be false positive inside payload
                self.total_crc_errors += 1
                del self._buffer[0]
                continue

            # 4. Valid Frame confirmed!
            del self._buffer[:total_frame_len]
            payload = candidate[3:3 + payload_len]

            # Message number is first 12 bits of payload
            if payload_len >= 2:
                msg_type = (payload[0] << 4) | (payload[1] >> 4)
            else:
                msg_type = 0

            frame = RTCMFrame(candidate, msg_type, payload_len, payload)
            self._parse_frame_payload(frame)

            self.total_frames_decoded += 1
            self.message_counts[msg_type] = self.message_counts.get(msg_type, 0) + 1
            frames.append(frame)

        return frames

    def _parse_frame_payload(self, frame: RTCMFrame):
        """Parses specific RTCM messages (e.g. 1005/1006 Antenna Reference Point)."""
        if frame.message_type in (1005, 1006) and len(frame.payload) >= 17:
            try:
                reader = BitReader(frame.payload)
                msg_type = reader.read_bits(12)
                station_id = reader.read_bits(12)
                itrf_year = reader.read_bits(6)
                gps_ind = reader.read_bits(1)
                glo_ind = reader.read_bits(1)
                gal_ind = reader.read_bits(1)
                ref_station_ind = reader.read_bits(1)

                # ECEF X: 38 bits signed, scale factor 0.0001 meters
                ecef_x_raw = reader.read_signed_bits(38)
                ecef_x = ecef_x_raw * 0.0001

                single_osc = reader.read_bits(1)
                reserved = reader.read_bits(1)

                # ECEF Y: 38 bits signed, scale factor 0.0001 meters
                ecef_y_raw = reader.read_signed_bits(38)
                ecef_y = ecef_y_raw * 0.0001

                quarter_cycle = reader.read_bits(2)

                # ECEF Z: 38 bits signed, scale factor 0.0001 meters
                ecef_z_raw = reader.read_signed_bits(38)
                ecef_z = ecef_z_raw * 0.0001

                lat, lon, alt = ecef_to_wgs84(ecef_x, ecef_y, ecef_z)

                frame.metadata = {
                    "station_id": station_id,
                    "ecef_x": ecef_x,
                    "ecef_y": ecef_y,
                    "ecef_z": ecef_z,
                    "latitude": round(lat, 7),
                    "longitude": round(lon, 7),
                    "altitude": round(alt, 3),
                    "gps_indicator": gps_ind,
                    "glonass_indicator": glo_ind,
                    "galileo_indicator": gal_ind
                }
                self.last_base_position = {
                    "lat": frame.metadata["latitude"],
                    "lon": frame.metadata["longitude"],
                    "alt": frame.metadata["altitude"]
                }
            except Exception as e:
                frame.metadata["error"] = str(e)


def build_rtcm_frame(payload: bytes) -> bytes:
    """
    Wraps payload bytes into a standard RTCM 3.x frame
    with Preamble 0xD3, 10-bit length, and calculated CRC-24Q.
    """
    payload_len = len(payload)
    if payload_len > 1023:
        raise ValueError(f"Payload length {payload_len} exceeds RTCM3 max of 1023")

    header = bytearray([
        0xD3,
        (payload_len >> 8) & 0x03,
        payload_len & 0xFF
    ])
    header_and_payload = bytes(header) + payload
    crc = calculate_crc24q(header_and_payload)

    crc_bytes = bytes([
        (crc >> 16) & 0xFF,
        (crc >> 8) & 0xFF,
        crc & 0xFF
    ])
    return header_and_payload + crc_bytes


def build_rtcm_1005(station_id: int, lat_deg: float, lon_deg: float, alt_m: float) -> bytes:
    """
    Constructs a valid RTCM Message 1005 (Stationary RTK Reference Station ARP).
    Converts WGS-84 to ECEF and builds bits compliant with RTCM 10403.3.
    """
    x, y, z = wgs84_to_ecef(lat_deg, lon_deg, alt_m)
    ecef_x_raw = int(round(x / 0.0001))
    ecef_y_raw = int(round(y / 0.0001))
    ecef_z_raw = int(round(z / 0.0001))

    writer = BitWriter()
    writer.write_bits(1005, 12)       # Message Type
    writer.write_bits(station_id, 12) # Station ID
    writer.write_bits(0, 6)           # ITRF realization year
    writer.write_bits(1, 1)           # GPS Indicator
    writer.write_bits(1, 1)           # GLONASS Indicator
    writer.write_bits(1, 1)           # Galileo Indicator
    writer.write_bits(0, 1)           # Reference Station Indicator
    writer.write_bits(ecef_x_raw, 38) # ARP ECEF-X
    writer.write_bits(0, 1)           # Single Receiver Oscillator
    writer.write_bits(0, 1)           # Reserved
    writer.write_bits(ecef_y_raw, 38) # ARP ECEF-Y
    writer.write_bits(0, 2)           # Quarter cycle indicator
    writer.write_bits(ecef_z_raw, 38) # ARP ECEF-Z

    payload = writer.to_bytes()
    return build_rtcm_frame(payload)


def build_mock_msm4(msg_type: int, station_id: int, num_sats: int = 8) -> bytes:
    """
    Constructs a structurally valid RTCM3 MSM4 packet (e.g. 1074 GPS, 1084 GLONASS,
    1094 Galileo, 1124 BeiDou) with proper header, satellite mask, and CRC-24Q.
    """
    writer = BitWriter()
    writer.write_bits(msg_type, 12)   # Message Type (e.g. 1074)
    writer.write_bits(station_id, 12) # Station ID
    writer.write_bits(123456, 30)     # GNSS Epoch Time
    writer.write_bits(0, 1)           # Multiple Message Bit
    writer.write_bits(0, 3)           # IODS
    writer.write_bits(0, 7)           # Reserved
    writer.write_bits(0, 2)           # Clock Steering Indicator
    writer.write_bits(0, 2)           # External Clock Indicator
    writer.write_bits(0, 1)           # Smoothing Indicator
    writer.write_bits(0, 3)           # Smoothing Interval

    # Satellite mask (64 bits) - mark first `num_sats` satellites
    sat_mask = (1 << num_sats) - 1
    writer.write_bits(sat_mask, 64)

    # Signal mask (32 bits) - 1 signal
    writer.write_bits(1, 32)

    # Cell mask (num_sats * 1 signals)
    writer.write_bits((1 << num_sats) - 1, num_sats)

    # Simplified mock observation fields for the satellites
    for _ in range(num_sats):
        writer.write_bits(10, 10)  # Rough range
        writer.write_bits(5, 14)   # Fine range
        writer.write_bits(40, 6)   # CNR / SNR

    payload = writer.to_bytes()
    return build_rtcm_frame(payload)
