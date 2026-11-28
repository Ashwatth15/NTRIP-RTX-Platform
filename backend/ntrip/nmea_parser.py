"""
NMEA-0183 Parser and Formatter, specifically focused on $GPGGA and $GNGGA sentences
used by NTRIP Rovers to communicate coordinates to the Caster.
"""

from typing import Optional, Dict, Any

def calculate_nmea_checksum(sentence: str) -> str:
    """Calculates XOR checksum over NMEA sentence between '$' and '*'."""
    content = sentence
    if content.startswith('$'):
        content = content[1:]
    if '*' in content:
        content = content.split('*')[0]

    csum = 0
    for char in content:
        csum ^= ord(char)
    return f"{csum:02X}"

def parse_nmea_gga(sentence: str) -> Optional[Dict[str, Any]]:
    """
    Parses a $GPGGA or $GNGGA sentence and extracts rover positioning data.
    Returns dictionary with parsed fields or None if invalid.
    """
    sentence = sentence.strip()
    if not sentence.startswith('$') or ('GGA' not in sentence):
        return None

    # Check checksum if present
    if '*' in sentence:
        parts = sentence.split('*')
        body = parts[0]
        expected_cs = parts[1][:2].upper()
        if calculate_nmea_checksum(body) != expected_cs:
            return None
    else:
        body = sentence

    fields = body.split(',')
    if len(fields) < 10:
        return None

    # fields[0]: $GPGGA / $GNGGA
    # fields[1]: UTC Time (hhmmss.ss)
    # fields[2]: Latitude (ddmm.mmmmm)
    # fields[3]: N / S
    # fields[4]: Longitude (dddmm.mmmmm)
    # fields[5]: E / W
    # fields[6]: Fix quality (0=inv, 1=GPS, 2=DGPS, 4=RTK Fixed, 5=RTK Float)
    # fields[7]: Number of Satellites
    # fields[8]: HDOP
    # fields[9]: Altitude (meters)
    try:
        raw_lat = fields[2]
        lat_dir = fields[3].upper()
        raw_lon = fields[4]
        lon_dir = fields[5].upper()

        if not raw_lat or not raw_lon:
            return None

        # Convert ddmm.mmmmm to decimal degrees
        lat_deg = float(raw_lat[:2])
        lat_min = float(raw_lat[2:])
        latitude = lat_deg + (lat_min / 60.0)
        if lat_dir == 'S':
            latitude = -latitude

        # Longitude dddmm.mmmmm
        lon_deg = float(raw_lon[:3])
        lon_min = float(raw_lon[3:])
        longitude = lon_deg + (lon_min / 60.0)
        if lon_dir == 'W':
            longitude = -longitude

        fix_quality = int(fields[6]) if fields[6] else 0
        num_sats = int(fields[7]) if fields[7] else 0
        hdop = float(fields[8]) if fields[8] else 99.9
        altitude = float(fields[9]) if fields[9] else 0.0

        fix_descriptions = {
            0: "Invalid",
            1: "Autonomous GPS (SPS)",
            2: "Differential GPS (DGPS)",
            4: "RTK Fixed (Centimeter)",
            5: "RTK Float (Decimeter)"
        }

        return {
            "sentence": sentence,
            "utc_time": fields[1],
            "latitude": round(latitude, 7),
            "longitude": round(longitude, 7),
            "fix_quality": fix_quality,
            "fix_mode": fix_descriptions.get(fix_quality, "Unknown"),
            "satellites": num_sats,
            "hdop": hdop,
            "altitude": round(altitude, 2)
        }
    except (ValueError, IndexError):
        return None

def format_nmea_gga(
    lat_deg: float,
    lon_deg: float,
    alt_m: float = 215.0,
    fix_quality: int = 4,
    satellites: int = 18,
    hdop: float = 0.9,
    utc_time: str = "120000.00"
) -> str:
    """Formats coordinates into a valid standard $GNGGA sentence with checksum."""
    lat_sign = 'N' if lat_deg >= 0 else 'S'
    abs_lat = abs(lat_deg)
    lat_d = int(abs_lat)
    lat_m = (abs_lat - lat_d) * 60.0
    lat_str = f"{lat_d:02d}{lat_m:07.4f}"

    lon_sign = 'E' if lon_deg >= 0 else 'W'
    abs_lon = abs(lon_deg)
    lon_d = int(abs_lon)
    lon_m = (abs_lon - lon_d) * 60.0
    lon_str = f"{lon_d:03d}{lon_m:07.4f}"

    body = f"$GNGGA,{utc_time},{lat_str},{lat_sign},{lon_str},{lon_sign},{fix_quality},{satellites:02d},{hdop:.1f},{alt_m:.1f},M,0.0,M,,"
    checksum = calculate_nmea_checksum(body)
    return f"{body}*{checksum}\r\n"
