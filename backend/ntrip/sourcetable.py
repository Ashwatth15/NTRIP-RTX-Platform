"""
NTRIP Sourcetable Generator and Parser.
Implements standard NTRIP 1.0/2.0 Sourcetable format (CAS, NET, STR, ENDSOURCETABLE).
"""

from typing import List, Dict, Optional, Any

class MountpointEntry:
    """Represents an STR (Stream) record in the NTRIP Sourcetable."""
    def __init__(
        self,
        mountpoint: str,
        identifier: str = "CampusBase",
        format_type: str = "RTCM 3.3",
        format_details: str = "1005(1),1074(1),1084(1),1094(1),1124(1)",
        carrier: int = 2,
        nav_system: str = "GPS+GLO+GAL+BDS",
        network: str = "MajorNet",
        country: str = "IND",
        latitude: float = 28.6139,
        longitude: float = 77.2090,
        nmea: int = 1,
        solution: int = 0,
        generator: str = "MajorProjectGenerator",
        compression: str = "none",
        authentication: str = "B",  # N=None, B=Basic, D=Digest
        fee: str = "N",
        bitrate: int = 9600,
        misc: str = "none"
    ):
        self.mountpoint = mountpoint.strip().lstrip('/')
        self.identifier = identifier
        self.format_type = format_type
        self.format_details = format_details
        self.carrier = carrier
        self.nav_system = nav_system
        self.network = network
        self.country = country
        self.latitude = latitude
        self.longitude = longitude
        self.nmea = nmea
        self.solution = solution
        self.generator = generator
        self.compression = compression
        self.authentication = authentication
        self.fee = fee
        self.bitrate = bitrate
        self.misc = misc

    def to_sourcetable_line(self) -> str:
        """Formats the mountpoint entry into standard STR;... line."""
        fields = [
            "STR",
            self.mountpoint,
            self.identifier,
            self.format_type,
            self.format_details,
            str(self.carrier),
            self.nav_system,
            self.network,
            self.country,
            f"{self.latitude:.2f}",
            f"{self.longitude:.2f}",
            str(self.nmea),
            str(self.solution),
            self.generator,
            self.compression,
            self.authentication,
            self.fee,
            str(self.bitrate),
            self.misc
        ]
        return ";".join(fields) + ";\r\n"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "mountpoint": self.mountpoint,
            "identifier": self.identifier,
            "format": self.format_type,
            "format_details": self.format_details,
            "carrier": self.carrier,
            "nav_system": self.nav_system,
            "network": self.network,
            "country": self.country,
            "latitude": self.latitude,
            "longitude": self.longitude,
            "nmea": self.nmea,
            "authentication": self.authentication,
            "bitrate": self.bitrate
        }


class Sourcetable:
    """Manages sourcetable entries and renders standard response."""
    def __init__(
        self,
        caster_host: str = "127.0.0.1",
        caster_port: int = 2101,
        caster_identifier: str = "MajorProjectCaster",
        operator: str = "AcademicRTK",
        country: str = "IND"
    ):
        self.caster_host = caster_host
        self.caster_port = caster_port
        self.caster_identifier = caster_identifier
        self.operator = operator
        self.country = country
        self.mountpoints: Dict[str, MountpointEntry] = {}

    def add_mountpoint(self, entry: MountpointEntry):
        self.mountpoints[entry.mountpoint.lower()] = entry

    def remove_mountpoint(self, mountpoint: str):
        key = mountpoint.strip().lstrip('/').lower()
        if key in self.mountpoints:
            del self.mountpoints[key]

    def get_mountpoint(self, mountpoint: str) -> Optional[MountpointEntry]:
        return self.mountpoints.get(mountpoint.strip().lstrip('/').lower())

    def generate_sourcetable_text(self) -> str:
        """Constructs standard full NTRIP sourcetable response body."""
        lines = []
        # CAS line
        lines.append(f"CAS;{self.caster_host};{self.caster_port};{self.caster_identifier};{self.operator};0;{self.country};0.00;0.00;none;0;\r\n")
        # NET line
        lines.append(f"NET;MajorNet;{self.operator};B;N;http://{self.caster_host}:8000;none;none;\r\n")
        # STR lines
        for entry in self.mountpoints.values():
            lines.append(entry.to_sourcetable_line())
        # End tag
        lines.append("ENDSOURCETABLE\r\n")
        return "".join(lines)

    def generate_http_response(self) -> bytes:
        """Returns HTTP/1.0 response with Sourcetable payload."""
        body = self.generate_sourcetable_text()
        header = (
            "SOURCETABLE 200 OK\r\n"
            f"Server: {self.caster_identifier}/1.0\r\n"
            "Content-Type: text/plain\r\n"
            f"Content-Length: {len(body.encode('utf-8'))}\r\n"
            "Connection: close\r\n"
            "\r\n"
        )
        return (header + body).encode("utf-8")

def parse_sourcetable_text(text: str) -> List[Dict[str, Any]]:
    """Parses a raw sourcetable text received from a remote Caster."""
    results = []
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("STR;"):
            parts = line.split(";")
            if len(parts) >= 18:
                results.append({
                    "mountpoint": parts[1],
                    "identifier": parts[2],
                    "format": parts[3],
                    "format_details": parts[4],
                    "carrier": parts[5],
                    "nav_system": parts[6],
                    "network": parts[7],
                    "country": parts[8],
                    "latitude": float(parts[9]) if parts[9] else 0.0,
                    "longitude": float(parts[10]) if parts[10] else 0.0,
                    "nmea": parts[11],
                    "authentication": parts[15],
                    "bitrate": parts[17]
                })
    return results
