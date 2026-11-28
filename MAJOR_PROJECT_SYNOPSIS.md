# Major Project Synopsis
### on
## DEVELOPMENT OF NTRIP CASTER, NTRIP CLIENT AND NTRIP SERVER ON WEB/MOBILE PLATFORM FOR RTK CORRECTION TRANSMISSION AND RECEPTION

**In partial fulfillment of requirements for the degree of**  
### BACHELOR OF TECHNOLOGY
#### IN
#### COMPUTER SCIENCE & ENGINEERING
#### (ARTIFICIAL INTELLIGENCE AND DATA SCIENCE)

**Submitted by:**  
- **ASHWATTH KUMBHKAR [23100BTCSAII14274]**  
- **AMAN GOUD [23100BTCSAII14265]**  
- **ASHUTOSH SENGAR [23100BTCSAII14273]**  

*Under the guidance of*  
**PROF. JUHI SHRIVASTAVA**  
Assistant Professor, Department of AI & Data Science  

**DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE**  
**SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY**  
**SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE**  
**JUL-DEC-2026**  

---

### SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY
### DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE

#### Abstract
Global Navigation Satellite Systems (GNSS) are fundamental to modern positioning, navigation, and timing infrastructure. However, standalone GNSS receivers suffer from atmospheric delays (ionospheric and tropospheric refraction), satellite orbital errors, and clock drifts, limiting precision to several meters. Real-Time Kinematic (RTK) positioning overcomes these limits by utilizing carrier-phase differential observations transmitted from a reference base station to mobile rover receivers, achieving centimeter-level accuracy. Networked Transport of RTCM via Internet Protocol (NTRIP) is the international standard protocol (RTCM 10410.1) for disseminating differential GNSS corrections over wireless IP networks.

This Major Project delivers an end-to-end, production-grade NTRIP Caster, NTRIP Server, and NTRIP Client ecosystem engineered on asynchronous Python and a responsive React web/mobile platform. The proposed system features an asynchronous multi-client NTRIP Caster supporting sourcetable generation, Basic authentication, dynamic mountpoint management, and RTCM3 binary broadcasting with CRC-24Q parity validation. The autonomous NTRIP Server ingests real-time RTCM3 corrections from physical GNSS hardware via RS-232 serial UART or laboratory simulators, sustaining persistent caster sessions with automatic backoff reconnection. The accompanying NTRIP Client discovers mountpoints, streams corrections, and feeds a simulated RTK rover engine. Real-time telemetry, session metrics, packet statistics, and geospatial coordinates are propagated via WebSockets to an interactive React-Leaflet dashboard, providing a complete RTK platform for academic and commercial deployments.

#### 1. INTRODUCTION
Precision geospatial positioning is indispensable across modern technology domains, including autonomous navigation, unmanned aerial vehicle (UAV) surveying, precision agriculture, and structural deformation monitoring [1], [2]. While consumer satellite receivers provide meter-level accuracy, centimeter-level precision requires differential carrier-phase processing through RTK algorithms [3], broadcasting corrections from surveyed base stations to rovers with sub-second latency in RTCM3 binary format.

Historically, RTK correction transmission relied on short-range UHF/VHF radio modems, which are constrained by line-of-sight propagation, licensing restrictions, and limited operational radii [4]. The NTRIP standard resolved these constraints by encapsulating RTCM streams over standard TCP/IP protocols using HTTP/1.1 semantics, enabling correction dissemination over cellular (4G/5G) and Wi-Fi networks [5]. However, existing caster implementations (e.g., legacy BKG NtripBroadcaster or proprietary commercial platforms) are closed-source, expensive, or built on outdated codebases lacking modern REST APIs, real-time WebSocket telemetry, interactive maps, and modular extensibility [6]. This project bridges that gap by delivering an asynchronous, open-source NTRIP architecture integrated with a responsive web dashboard.

#### 2. PROBLEM DOMAIN
Modern high-precision positioning workflows face four core operational bottlenecks: (1) high financial barriers and proprietary lock-in imposed by commercial GNSS correction networks, (2) lack of transparent, real-time telemetry for monitoring RTCM stream health and client sessions, (3) brittle connection handling in legacy casters during intermittent cellular coverage, and (4) absence of hardware-independent simulation environments for academic validation without costly multi-frequency GNSS hardware. To eliminate these challenges, the proposed work defines the following objectives:

---

### SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY
### DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE

- **• Design and implement an asynchronous Python-based NTRIP Caster** adhering to the RTCM 10410.1 standard, supporting sourcetable negotiation, dynamic mountpoints, and multi-client RTCM3 broadcasting.
- **• Build an autonomous NTRIP Server** capable of ingesting raw RTCM3 streams from physical GNSS serial UART receivers or simulated sources with automatic exponential backoff reconnection.
- **• Implement an authenticated NTRIP Client** that queries casters, parses sourcetables, streams differential corrections, and computes simulated rover RTK trajectory solutions.
- **• Engineer a full-stack telemetry and management dashboard** using FastAPI, SQLite, WebSockets, and React 18 for live map visualization, packet inspection, and system logging.

#### 3. SOLUTION DOMAIN
The proposed solution adopts a Clean Layered Architecture separating Presentation (React 18 SPA & FastAPI REST/WebSocket controllers), Application Telemetry Services (RTCMFrameDecoder & MountpointManager), Domain Models (SQLAlchemy session and mountpoint schemas), and Infrastructure Sockets (Asyncio TCP Caster, PySerial UART). Security is enforced via stateless JSON Web Tokens (15-minute access tokens paired with secure HTTP-only refresh cookies), Bcrypt password hashing (12 salt rounds), CORS middleware, and strict Role-Based Access Control (RBAC) route guards.

In the SQLite relational database, Mountpoints, Sessions, SystemEvents, and RTCMStatistics are persisted under Write-Ahead Logging (WAL) for concurrent read-write performance without socket blocking. During transmission, an asynchronous parser synchronizes on 0xD3 preambles, extracts 10-bit payload lengths, decodes standard RTCM messages (1004 GPS L1/L2, 1005 antenna reference, 1074-1084 MSM4 GPS/GLONASS), and validates 24-bit Qualcomm CRC-24Q parity checksums. Clients subscribe to mountpoints via isolated asyncio ring buffers, isolating slow mobile clients from upstream throughput and preventing backpressure degradation. An event-driven telemetry bridge broadcasts sub-second packet rates, throughput, and geodetic coordinates to connected web dashboards via WebSockets. For hardware-independent validation, dual-mode RTCM3 generators simulate WGS84 trajectory baselines and replay recorded multi-constellation binaries, ensuring complete laboratory reproducibility.

#### 4. SYSTEM DOMAIN
The platform is engineered using modern open-source technologies selected for asynchronous concurrency, low latency, and cross-platform portability. Frontend: React.js 18, Vite, Tailwind CSS, Lucide Icons, and Leaflet with React-Leaflet for interactive geographic positioning maps, deployed on Nginx/Vercel. Backend: Python 3.13, Asyncio for non-blocking TCP socket networking on port 2101, FastAPI and Uvicorn for REST APIs, PySerial for RS-232/USB hardware GNSS receiver integration, and PyJWT for stateless authentication. Database: SQLite with WAL mode and SQLAlchemy Async ORM for session logging and mountpoint metadata persistence. DevOps & QA: Git/GitHub, Pytest, Pytest-Asyncio, and Docker containerization. Development and hardware testing are conducted on systems equipped with an Intel Core i5/i7 processor, 16 GB RAM, 512 GB SSD, running Windows 11 / Ubuntu 22.04 LTS.

#### 5. APPLICATION DOMAIN

---

### SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY
### DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE

The primary application domain encompasses high-precision civilian and industrial positioning workflows, including precision agriculture (autonomous tractor autosteer, variable-rate fertilizer application), geodetic land surveying, unmanned aerial vehicle (UAV) photogrammetry and LiDAR mapping, and autonomous mobile robotics. Secondary users include civil infrastructure deformation monitoring (dams, bridges, and high-rise structures), open-pit mining fleet navigation, and port container automation. Beyond commercial deployment, the modular architecture serves as an open educational and research testbed for academic institutions investigating GNSS atmospheric modeling, multi-constellation positioning algorithms, and low-cost RTK rover receiver development.

#### 6. EXPECTED OUTCOME
- **• A fully operational, standards-compliant NTRIP Caster** supporting dynamic mountpoints, authentication, and multi-client concurrent RTCM3 stream distribution.
- **• An autonomous NTRIP Server** with hardware serial UART and laboratory simulation interfaces, featuring automatic fault recovery and exponential backoff reconnection.
- **• A feature-complete NTRIP Client** providing mountpoint discovery, RTCM3 stream reception, and simulated RTK rover positioning calculations.
- **• A responsive web and mobile dashboard** featuring live WebSocket telemetry, real-time Leaflet map tracking, RTCM frame inspection, and exportable audit logs.

#### 7. REFERENCES
- **[1]** Radio Technical Commission for Maritime Services, "RTCM Standard 10410.1: Networked Transport of RTCM via Internet Protocol (NTRIP) - Version 2.0," RTCM Special Committee No. 104, Arlington, VA, 2011.
- **[2]** Radio Technical Commission for Maritime Services, "RTCM Standard 10403.3: Differential GNSS (Global Navigation Satellite Systems) Services - Version 3," RTCM Special Committee No. 104, Arlington, VA, 2016.
- **[3]** P. J. G. Teunissen and O. Montenbruck, Eds., *Springer Handbook of Global Navigation Satellite Systems*, Cham: Springer International Publishing, 2017.
- **[4]** G. Weber, L. Gebhard, and H. Stürze, "Networked Transport of RTCM via Internet Protocol (NTRIP) - Data Transfer for Mobile Positioning," in *Proceedings of ION GPS/GNSS*, Portland, OR, 2003, pp. 248-254.
- **[5]** BKG (Federal Agency for Cartography and Geodesy), "BNC - BKG Ntrip Client / Caster Documentation and Software Guidelines," Frankfurt, Germany, 2024.
- **[6]** FastAPI, Python Software Foundation, React 18, and Leaflet.js Official Technical Documentation and Architectural Guidelines, 2026.
