"""
Realistic GNSS RTCM3 and Moving Rover Simulation Engine.
Feeds valid RTCM 3.3 multi-constellation frames into the standard NTRIP Server
and simulates moving rover kinematics transmitting NMEA GGA over the NTRIP Client socket.
"""

import asyncio
import math
import time
import logging
from typing import Optional

from backend.ntrip.rtcm_decoder import build_rtcm_1005, build_mock_msm4
from backend.ntrip.server import NtripServer
from backend.ntrip.client import NtripClient
from backend.services.ntrip_manager import ntrip_manager
from backend.services.logger_service import logger_service

logger = logging.getLogger("ntrip.simulator")

class SimulationRunner:
    def __init__(
        self,
        base_lat: float = 28.6139,
        base_lon: float = 77.2090,
        base_alt: float = 215.0,
        mountpoint: str = "CAMPUS_BASE",
        password: str = "basepass123"
    ):
        self.base_lat = base_lat
        self.base_lon = base_lon
        self.base_alt = base_alt
        self.mountpoint = mountpoint
        self.password = password

        self.is_running = False
        self._generator_task: Optional[asyncio.Task] = None
        self.server: Optional[NtripServer] = None
        self.client: Optional[NtripClient] = None
        self.step_angle = 0.0

    async def start(self):
        """Starts real NTRIP Server, real NTRIP Client and periodic packet generator."""
        if self.is_running:
            return
        self.is_running = True
        logger_service.add_log("INFO", "SIMULATOR", f"Starting RTCM3 Multi-Constellation Simulation on /{self.mountpoint.upper()}")

        # 1. Start real NTRIP Server connected to Caster
        self.server = NtripServer(
            caster_host="127.0.0.1",
            caster_port=ntrip_manager.caster.port,
            mountpoint=self.mountpoint,
            password=self.password,
            source_type="SIMULATOR",
            user_agent="AcademicSimulatedServer/1.0"
        )
        await self.server.start()

        # 2. Start real NTRIP Client connected to Caster
        self.client = NtripClient(
            caster_host="127.0.0.1",
            caster_port=ntrip_manager.caster.port,
            mountpoint=self.mountpoint,
            username="admin",
            password="admin123",
            send_nmea=True,
            nmea_interval=1.0,
            initial_lat=self.base_lat + 0.0006,
            initial_lon=self.base_lon + 0.0008,
            user_agent="AcademicSimulatedRover/1.0"
        )
        await self.client.start()

        # 3. Launch periodic packet generator task
        self._generator_task = asyncio.create_task(self._generator_loop())

    async def stop(self):
        """Gracefully halts simulation."""
        self.is_running = False
        if self._generator_task and not self._generator_task.done():
            self._generator_task.cancel()
        if self.client:
            await self.client.stop()
            self.client = None
        if self.server:
            await self.server.stop()
            self.server = None
        logger_service.add_log("INFO", "SIMULATOR", f"Simulation on /{self.mountpoint.upper()} terminated.")

    async def _generator_loop(self):
        """Emits RTCM3 frames at 1 Hz and updates simulated rover orbit."""
        station_id = 101
        try:
            while self.is_running:
                # 1. Generate RTCM 1005 Stationary ARP
                p1005 = build_rtcm_1005(station_id, self.base_lat, self.base_lon, self.base_alt)

                # 2. Generate MSM4 frames for 4 GNSS constellations
                p1074 = build_mock_msm4(1074, station_id, num_sats=9)   # GPS
                p1084 = build_mock_msm4(1084, station_id, num_sats=7)   # GLONASS
                p1094 = build_mock_msm4(1094, station_id, num_sats=8)   # Galileo
                p1124 = build_mock_msm4(1124, station_id, num_sats=10)  # BeiDou

                # 3. Feed frames into the real NTRIP Server queue
                if self.server and self.server.status == "CONNECTED":
                    self.server.push_rtcm_data(p1005)
                    self.server.push_rtcm_data(p1074)
                    self.server.push_rtcm_data(p1084)
                    self.server.push_rtcm_data(p1094)
                    self.server.push_rtcm_data(p1124)

                # 4. Simulate moving rover kinematic trajectory (walking in a smooth oval around base)
                self.step_angle += 0.08
                rover_lat = self.base_lat + 0.0007 * math.sin(self.step_angle)
                rover_lon = self.base_lon + 0.0009 * math.cos(self.step_angle)

                if self.client:
                    self.client.update_position(lat=rover_lat, lon=rover_lon, alt=self.base_alt - 1.5)

                await asyncio.sleep(1.0)
        except asyncio.CancelledError:
            pass
        except Exception as e:
            logger.error(f"Error in simulation loop: {e}")

# Global simulation runner
simulation_runner = SimulationRunner()
