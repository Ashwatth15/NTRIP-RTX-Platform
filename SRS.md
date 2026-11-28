# Software Requirements Specification (SRS)
### (Compliant with IEEE Std 830-1998 / ISO/IEC/IEEE 29148)
## DEVELOPMENT OF NTRIP CASTER, NTRIP CLIENT AND NTRIP SERVER ON WEB/MOBILE PLATFORM FOR RTK CORRECTION TRANSMISSION AND RECEPTION

**In partial fulfillment of requirements for the degree of**  
### BACHELOR OF TECHNOLOGY
#### IN COMPUTER SCIENCE & ENGINEERING
#### (ARTIFICIAL INTELLIGENCE AND DATA SCIENCE)

**Submitted by:**  
- **ASHWATTH KUMBHKAR [23100BTCSAII14274]**  
- **AMAN GOUD [23100BTCSAII14265]**  
- **ASHUTOSH SENGAR [23100BTCSAII14273]**  

*Under the guidance and mentorship of*  
**PROF. JUHI SHRIVASTAVA**  
Assistant Professor & Project Mentor, Department of AI & Data Science  

**DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE**  
**SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY**  
**SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE**  
**JUL-DEC-2026**  

---

## DOCUMENT CONTROL & TABLE OF CONTENTS

### Document Control
| Version | Date | Author(s) | Description of Changes |
| :--- | :--- | :--- | :--- |
| **1.0** | July 2026 | Ashwatth, Aman, Ashutosh | Initial baseline SRS drafted during Phase 1 (Weeks 1–2). System boundaries defined. |
| **1.1** | August 2026 | Ashwatth, Aman, Ashutosh | Added RTCM3 streaming parser specifications, CRC-24Q parity rules & RS-232 serial UART ingestion constraints. |
| **2.0** | September 2026 | Ashwatth, Aman, Ashutosh | Finalized WebSocket telemetry contracts, SQLite WAL schema, dual-token JWT security & NFR SLA targets. |

### Table of Contents
1. **1. INTRODUCTION**: 1.1 Purpose, 1.2 Scope, 1.3 Definitions, Acronyms & Abbreviations, 1.4 References, 1.5 Overview
2. **2. OVERALL DESCRIPTION**: 2.1 Product Perspective, 2.2 Product Functions, 2.3 User Classes & Characteristics, 2.4 Operating Environment, 2.5 Design & Implementation Constraints, 2.6 Assumptions & Dependencies
3. **3. EXTERNAL INTERFACE REQUIREMENTS**: 3.1 User Interfaces (UI), 3.2 Hardware Interfaces, 3.3 Software Interfaces, 3.4 Communications Interfaces
4. **4. SYSTEM FEATURES & FUNCTIONAL REQUIREMENTS**: 4.1 Multi-Tenant Auth & RBAC (FR-AUTH), 4.2 Core NTRIP Caster Engine (FR-CASTER), 4.3 Autonomous NTRIP Server (FR-SERVER), 4.4 High-Precision NTRIP Client (FR-CLIENT), 4.5 RTCM3 Frame Decoder & CRC-24Q (FR-DECODER), 4.6 Live WebSocket Telemetry & Logging (FR-TELEMETRY)
5. **5. NON-FUNCTIONAL REQUIREMENTS**: 5.1 Performance & Latency, 5.2 Security & Cryptography, 5.3 Reliability & High Availability, 5.4 Scalability & Maintainability
6. **6. DATA DICTIONARY & STATE MACHINE**: 6.1 Core SQLite Database Tables Data Dictionary, 6.2 Mountpoint & Client Lifecycle Finite State Machine (FSM)

---

## 1. INTRODUCTION

### 1.1 Purpose
This Software Requirements Specification (SRS) defines the complete functional, non-functional, architectural, and interface requirements for the "NTRIP Caster, NTRIP Client, and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception" (Project ID: NTRIP-RTK-2026). It serves as the authoritative technical contract for software engineers, embedded hardware specialists, QA evaluators, and faculty supervisors throughout the development lifecycle.

### 1.2 Scope
The product is a full-stack, standards-compliant differential GNSS correction infrastructure operating on Python 3.13 and React 18. It automates the end-to-end delivery of high-precision RTCM3 differential observations—from base station hardware ingestion over RS-232 serial UART or synthetic laboratory simulation, through an asynchronous multi-client TCP caster on port 2101, to authenticated field rovers and an interactive WebSocket telemetry dashboard.

### 1.3 Definitions, Acronyms, and Abbreviations
| Acronym / Term | Definition & Context |
| :--- | :--- |
| **GNSS / RTK** | Global Navigation Satellite Systems (GPS, GLONASS, Galileo, BeiDou) / Real-Time Kinematic carrier-phase positioning yielding centimeter precision. |
| **NTRIP** | Networked Transport of RTCM via Internet Protocol (RTCM 10410.1) – application-level protocol encapsulating differential GNSS correction streams over TCP/IP. |
| **RTCM3 / CRC-24Q** | Radio Technical Commission for Maritime Services standard 10403.3 binary frame format protected by a 24-bit Qualcomm cyclic redundancy check parity. |
| **NMEA-0183 / GGA** | National Marine Electronics Association standard specification for rover position strings transmitting latitude, longitude, and elevation back to the caster. |
| **WGS84 / ECEF** | World Geodetic System 1984 ellipsoid and Earth-Centered Earth-Fixed cartesian coordinate frames utilized for antenna baseline computations. |
| **JWT / WSS** | JSON Web Token stateless session bearer / WebSocket Secure bi-directional persistent duplex channel for sub-second telemetry broadcasting. |

### 1.4 References & 1.5 Overview
This document conforms to IEEE Std 830-1998 and references RTCM Standard 10410.1 (NTRIP v2.0) and RTCM Standard 10403.3.

---

## 2. OVERALL DESCRIPTION

### 2.1 Product Perspective & 2.2 Product Functions
The platform operates as a decoupled, multi-tiered real-time system: (1) Core TCP Caster managing concurrent server ingestion and client broadcast on port 2101, (2) Streaming RTCM3 decoder validating frames and CRC-24Q checksums, (3) Autonomous NTRIP Server sustaining base receiver links, (4) Authenticated NTRIP Client streaming corrections to field rovers, and (5) Web/Mobile Dashboard propagating live metrics via WebSockets.

### 2.3 User Classes and Characteristics
| User Persona | Privilege Level | Primary Responsibilities & System Interactions |
| :--- | :--- | :--- |
| **System Administrator** | Super-Admin (Level 4) | Configures TCP ports, creates and revokes mountpoint credentials, monitors server resource consumption, inspects audit logs, manages user permissions. |
| **Base Station Operator** | Source Provider (Level 3) | Connects physical GNSS base receivers or simulation feeds to the caster via NTRIP Server, broadcasts RTCM3 corrections, monitors uplink integrity. |
| **Field Rover Surveyor** | Client Subscriber (Level 2) | Connects mobile rover equipment, discovers active mountpoints from sourcetable, transmits NMEA GGA coordinates, receives differential corrections. |
| **Academic Researcher** | Analyst (Level 2) | Executes synthetic RTCM3 baseline generation, replays recorded multi-constellation binaries, analyzes packet loss, exports session logs for research. |
| **Public Viewer** | Guest (Level 1) | Inspects public caster sourcetable, reviews active mountpoint availability, views general network status without administrative privileges. |

### 2.4 Operating Environment, Constraints & Assumptions
- **Client Environment:** Modern web browsers (Chrome 115+, Edge, Firefox, Safari) and mobile viewports supporting WebSocket connections and HTML5 Canvas/Leaflet mapping.
- **Server Environment:** Linux (Ubuntu 22.04 LTS) or Windows 10/11 running Python 3.13, Asyncio, and FastAPI. Hardware interfaces require standard RS-232/USB serial ports configured for GNSS receiver NMEA/RTCM baud rates (9600 to 115200 bps).
- **Constraints & Assumptions:** Network transmission must maintain sub-second correction distribution to prevent rover carrier-phase lock loss; SQLite database operations must enforce Write-Ahead Logging (WAL) to prevent socket thread blocking; physical base stations are assumed to occupy accurately surveyed geodetic coordinates.

---

## 3. EXTERNAL INTERFACE REQUIREMENTS

### 3.1 User Interfaces (UI)
Responsive React 18 Single Page Application styled with Tailwind CSS and Lucide icons. Includes SystemDashboard with live KPIs, MountpointManager table, ClientSessionViewer with disconnect triggers, RTCMFrameInspector with hex visualization, and an interactive Leaflet map rendering real-time base station and rover coordinates.

### 3.2 Hardware Interfaces
RS-232 / USB Virtual COM port UART interfaces communicating with physical multi-frequency GNSS receivers (e.g., u-blox ZED-F9P, Septentrio, Trimble) at configurable baud rates (default 115200 bps, 8 data bits, no parity, 1 stop bit).

### 3.3 Software Interfaces
1. FastAPI v0.115+ REST API engine served by Uvicorn ASGI server.
2. SQLite 3.45+ with WAL mode accessed via SQLAlchemy Async ORM.
3. PySerial 3.5 for serial UART receiver communications.
4. Leaflet.js v1.9+ with OpenStreetMap tiles for geographic map rendering.

### 3.4 Communications Interfaces
1. NTRIP v1.0 and v2.0 protocols over raw TCP/IP on port 2101.
2. Bi-directional WebSockets over WSS for sub-second telemetry broadcasting.
3. RESTful JSON administration endpoints over HTTPS (Port 8000).

---

## 4. SYSTEM FEATURES & FUNCTIONAL REQUIREMENTS

| Req. ID | Feature Name | Detailed Functional Requirement Specification |
| :--- | :--- | :--- |
| **FR-AUTH-01** | User Registration & Hashing | The system shall register administrative and surveyor accounts, hashing passwords using Bcrypt with 12 salt rounds prior to SQLite persistence. |
| **FR-AUTH-02** | Dual-Token JWT Session | The system shall issue a 15-minute access JWT and a 7-day HTTP-only refresh cookie, enabling transparent Axios token renewal on HTTP 401. |
| **FR-AUTH-03** | NTRIP Basic Authentication | The Caster shall authenticate incoming NTRIP source uplinks and rover client subscriptions against stored mountpoint credentials using HTTP Basic Auth. |
| **FR-CASTER-01** | Sourcetable Generation | The Caster shall dynamically generate an RTCM 10410.1 compliant sourcetable containing STR, CAS, and NET records upon receiving an unauthenticated HTTP GET. |
| **FR-CASTER-02** | Multi-Client Broadcasting | The Caster shall broadcast incoming RTCM3 frames to multiple simultaneous subscribers connected to the same mountpoint using non-blocking asyncio queues. |
| **FR-CASTER-03** | Dynamic Mountpoint Lifecycle | The system shall automatically register mountpoints upon valid server connection and purge inactive mountpoints upon socket disconnection. |
| **FR-SERVER-01** | Hardware & Simulator Ingestion | The NTRIP Server shall ingest raw RTCM3 streams from physical serial UART receivers or laboratory synthetic/replay generators without data loss. |
| **FR-SERVER-02** | Automatic Reconnection | The NTRIP Server shall detect TCP socket drops and execute automated exponential backoff reconnection (1s, 2s, 4s, up to 30s max interval). |
| **FR-CLIENT-01** | Mountpoint Discovery | The NTRIP Client shall query the caster's sourcetable, parse available streams, and allow automated or manual selection of the optimal correction source. |
| **FR-CLIENT-02** | NMEA GGA Position Feedback | The Client shall periodically transmit standard NMEA-0183 GGA position strings to the caster to support Virtual Reference Station (VRS) workflows. |
| **FR-DECODER-01** | Streaming Frame Parser | The decoder shall synchronize on 0xD3 preambles, extract 10-bit payload lengths, and classify RTCM message types (1004, 1005, 1074–1084 MSM4). |
| **FR-DECODER-02** | CRC-24Q Parity Check | The decoder shall compute a 24-bit Qualcomm CRC-24Q checksum over each received frame and discard corrupted packets before client distribution. |
| **FR-TELEMETRY-01** | Live WebSocket Telemetry | The backend shall broadcast sub-second throughput (bytes/sec), packet counts, active client sessions, and coordinates to connected dashboards via WebSockets. |
| **FR-TELEMETRY-02** | Audit Logging & Export | The system shall record time-tagged system events, authentication attempts, and socket disconnections, providing CSV and JSON export capabilities. |

---

## 5. NON-FUNCTIONAL REQUIREMENTS (NFR)

| NFR ID | Quality Attribute | Quantitative Target & Verification Standard |
| :--- | :--- | :--- |
| **NFR-PERF-01** | Distribution Latency | The Caster shall forward RTCM3 packets from server socket to client sockets within 100 milliseconds under 95th percentile load conditions. |
| **NFR-PERF-02** | WebSocket Broadcast Delay | Telemetry metrics shall update the connected web dashboard within 150 milliseconds of database or socket state mutation. |
| **NFR-SEC-01** | Transport Security & Auth | All web administrative traffic shall enforce TLS 1.3 / HTTPS; passwords hashed with Bcrypt (12 rounds); caster sockets protected by HTTP Basic Auth. |
| **NFR-SEC-02** | Data Integrity Hardening | Corrupted RTCM frames shall be rejected with 100% precision via CRC-24Q parity validation; REST endpoints protected against SQL injection via ORM parameterization. |
| **NFR-REL-01** | System Availability SLA | The platform shall maintain >= 99.9% uptime during operational testing, recovering from server disconnects automatically without requiring process restarts. |
| **NFR-SCAL-01** | Concurrent Scalability | Asynchronous non-blocking I/O shall support at least 1,000 concurrent rover client connections per server instance without thread starvation. |
| **NFR-MAINT-01** | Code Quality & Test Coverage | All networking, decoding, and REST modules shall achieve 100% pass rates across automated Pytest unit and integration test suites. |

---

## 6. DATA DICTIONARY & FINITE STATE MACHINE

### 6.1 Core SQLite Database Tables Data Dictionary
| Table Name | Primary Attributes & Data Types | Architectural & Persistence Role |
| :--- | :--- | :--- |
| **users** | id (INTEGER PK), username (VARCHAR UNIQUE), password_hash (VARCHAR), role (VARCHAR), created_at (DATETIME) | Stores administrative and field surveyor credentials with Bcrypt password hashes and RBAC privilege roles. |
| **mountpoints** | id (INTEGER PK), name (VARCHAR UNIQUE), format (VARCHAR), carrier (INTEGER), nav_system (VARCHAR), latitude (FLOAT), longitude (FLOAT), is_active (BOOLEAN) | Stores registered NTRIP mountpoint streams, geodetic coordinates, RTCM formats, and active broadcast status. |
| **sessions** | id (INTEGER PK), session_id (VARCHAR UNIQUE), client_ip (VARCHAR), mountpoint (VARCHAR), connected_at (DATETIME), bytes_sent (INTEGER) | Tracks active and historical NTRIP client/server connection sessions, IP addresses, and transmitted bandwidth. |
| **rtcm_stats** | id (INTEGER PK), mountpoint (VARCHAR), msg_type (INTEGER), count (INTEGER), last_seen (DATETIME), crc_errors (INTEGER) | Aggregates per-mountpoint RTCM3 frame statistics, message types (1004, 1005, MSM4), and parity error counts. |
| **system_events** | id (INTEGER PK), timestamp (DATETIME), event_type (VARCHAR), level (VARCHAR), description (TEXT), source_ip (VARCHAR) | Maintains immutable time-tagged audit trails of authentication events, socket drops, and administrative operations. |

### 6.2 Mountpoint & Client Lifecycle Finite State Machine (FSM)
| From State | Event / Trigger | Guard Condition | To State | System Behavior |
| :--- | :--- | :--- | :--- | :--- |
| **DISCONNECTED** | Initiate Source TCP | Valid IP & Port 2101 | **AUTHENTICATING** | Socket opens; client transmits HTTP SOURCE request with Basic Auth credentials. |
| **AUTHENTICATING** | Verify Credentials | Credentials Match DB & Mountpoint Available | **STREAMING** | Caster responds with `ICY 200 OK`; registers mountpoint in sourcetable; starts ingestion loop. |
| **AUTHENTICATING** | Invalid Password | Credentials Mismatch | **DISCONNECTED** | Caster sends `HTTP/1.1 401 Unauthorized`; logs security event; terminates TCP socket. |
| **STREAMING** | Binary RTCM3 Ingest | Preamble == 0xD3 & CRC-24Q Valid | **STREAMING** | Frames decoded, statistics incremented, binary payload dispatched to subscriber queues. |
| **STREAMING** | Network Interruption | Socket Read Timeout > 15s | **RECONNECTING** | Caster unregisters mountpoint, purges subscriber queues; Server initiates backoff timer (1s..30s). |
| **RECONNECTING** | Backoff Timer Expired | Retry Count < Max Retries | **AUTHENTICATING** | Server re-establishes TCP socket and resubmits credentials to resume broadcast. |
