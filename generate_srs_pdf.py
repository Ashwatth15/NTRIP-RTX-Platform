"""
Script to generate exact 7-page IEEE-830 Software Requirements Specification (SRS) PDF
for the Major Project:
DEVELOPMENT OF NTRIP CASTER, NTRIP CLIENT AND NTRIP SERVER ON WEB/MOBILE PLATFORM FOR RTK CORRECTION TRANSMISSION AND RECEPTION
"""

import os
import subprocess
import base64
import pypdf

WORKSPACE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(WORKSPACE_DIR, "SRS.html")
PDF_PATH = os.path.join(WORKSPACE_DIR, "NTRIP_Software_Requirements_Specification.pdf")
MD_PATH = os.path.join(WORKSPACE_DIR, "SRS.md")
EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
LOGO_PATH = os.path.join(WORKSPACE_DIR, "svvv_logo.png")

with open(LOGO_PATH, "rb") as f:
    logo_b64 = base64.b64encode(f.read()).decode("utf-8")

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Software Requirements Specification (SRS) - NTRIP RTK Platform</title>
  <style>
    @page {{
      size: 210mm 297mm;
      margin: 14mm 18mm 14mm 18mm;
    }}

    * {{
      box-sizing: border-box;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}

    body {{
      font-family: 'Times New Roman', Times, serif;
      font-size: 10.5pt;
      line-height: 1.30;
      color: #000000;
      background: #ffffff;
      margin: 0;
      padding: 0;
      text-align: justify;
    }}

    .page-box {{
      width: 100%;
      height: 265mm;
      max-height: 265mm;
      page-break-after: always;
      break-after: page;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      border: 1.5px solid #000000;
      padding: 8mm 10mm;
      position: relative;
      overflow: hidden;
    }}

    .page-box:last-child {{
      page-break-after: auto;
      break-after: auto;
    }}

    .page-content {{
      flex: 1;
    }}

    /* Running Header & Footer */
    .running-header {{
      text-align: center;
      font-size: 8.5pt;
      font-style: italic;
      border-bottom: 0.5px solid #555555;
      padding-bottom: 3pt;
      margin-bottom: 8pt;
      text-transform: uppercase;
    }}

    .running-footer {{
      text-align: center;
      font-size: 8.5pt;
      border-top: 0.5px solid #555555;
      padding-top: 3pt;
      margin-top: 6pt;
    }}

    /* Headings */
    h1.doc-title {{
      font-size: 15pt;
      font-weight: bold;
      text-align: center;
      margin: 0 0 4pt 0;
    }}

    h2.section-heading {{
      font-size: 11pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 7pt 0 3pt 0;
      text-align: left;
    }}

    h3.sub-heading {{
      font-size: 10.5pt;
      font-weight: bold;
      margin: 5pt 0 2pt 0;
      text-align: left;
    }}

    p {{
      margin: 0 0 4.5pt 0;
      text-indent: 18pt;
      text-align: justify;
    }}

    /* Tables */
    table.spec-table {{
      width: 100%;
      border-collapse: collapse;
      margin: 3pt 0 4pt 0;
      font-size: 8.5pt;
      line-height: 1.25;
    }}

    table.spec-table th, table.spec-table td {{
      border: 1px solid #333333;
      padding: 1.8pt 3pt;
      text-align: left;
      vertical-align: top;
    }}

    table.spec-table th {{
      background-color: #f2f4f8;
      font-weight: bold;
      text-align: center;
    }}

    /* Cover Page Elements */
    .cover-wrap {{
      height: 100%;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      align-items: center;
      text-align: center;
      padding: 4mm 2mm;
    }}

    .cover-top {{
      width: 100%;
    }}

    .cover-title-main {{
      font-size: 15.5pt;
      font-weight: bold;
      margin: 0 0 3pt 0;
    }}

    .cover-sub-std {{
      font-size: 10.5pt;
      font-style: italic;
      margin: 0 0 8pt 0;
    }}

    .cover-for {{
      font-size: 11pt;
      font-style: italic;
      margin: 0 0 6pt 0;
    }}

    .cover-project-title {{
      font-size: 13.5pt;
      font-weight: bold;
      text-transform: uppercase;
      line-height: 1.32;
      max-width: 92%;
      margin: 0 auto 12pt auto;
    }}

    .cover-fulfillment {{
      font-size: 10.5pt;
      margin: 0 0 2pt 0;
    }}

    .cover-degree {{
      font-size: 11.5pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 2pt 0;
    }}

    .cover-dept-branch {{
      font-size: 11pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 12pt 0;
    }}

    .cover-submitted-by {{
      font-size: 11pt;
      font-weight: bold;
      margin: 0 0 4pt 0;
    }}

    .cover-students {{
      font-size: 10.5pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 2pt 0;
    }}

    .cover-guide-title {{
      font-size: 11pt;
      font-style: italic;
      margin: 8pt 0 2pt 0;
    }}

    .cover-guide-name {{
      font-size: 11.5pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 1pt 0;
    }}

    .cover-guide-desig {{
      font-size: 10pt;
      margin: 0 0 8pt 0;
    }}

    .cover-logo img {{
      height: 64px;
      width: auto;
    }}

    .cover-bottom {{
      width: 100%;
    }}

    .cover-inst {{
      font-size: 10.5pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 2pt 0;
    }}

    .cover-session {{
      font-size: 10.5pt;
      font-weight: bold;
      margin: 0;
    }}
  </style>
</head>
<body>

  <!-- ==================== PAGE 1: SRS COVER PAGE ==================== -->
  <div class="page-box" id="page-1">
    <div class="cover-wrap">
      <div class="cover-top">
        <div class="cover-title-main">Software Requirements Specification (SRS)</div>
        <div class="cover-sub-std">(Compliant with IEEE Std 830-1998 / ISO/IEC/IEEE 29148)</div>
        <div class="cover-for">for</div>
        <div class="cover-project-title">
          DEVELOPMENT OF NTRIP CASTER, NTRIP CLIENT AND NTRIP SERVER ON WEB/MOBILE PLATFORM FOR RTK CORRECTION TRANSMISSION AND RECEPTION
        </div>

        <div class="cover-fulfillment">In partial fulfillment of requirements for the degree of</div>
        <div class="cover-degree">BACHELOR OF TECHNOLOGY</div>
        <div class="cover-dept-branch">IN COMPUTER SCIENCE & ENGINEERING<br>(ARTIFICIAL INTELLIGENCE AND DATA SCIENCE)</div>

        <div class="cover-submitted-by">Submitted by:</div>
        <div class="cover-students">ASHWATTH KUMBHKAR [23100BTCSAII14274]</div>
        <div class="cover-students">AMAN GOUD [23100BTCSAII14265]</div>
        <div class="cover-students">ASHUTOSH SENGAR [23100BTCSAII14273]</div>

        <div class="cover-guide-title">Under the guidance and mentorship of</div>
        <div class="cover-guide-name">PROF. JUHI SHRIVASTAVA</div>
        <div class="cover-guide-desig">Assistant Professor &amp; Project Mentor, Department of AI &amp; Data Science</div>
      </div>

      <div class="cover-logo">
        <img src="data:image/png;base64,{logo_b64}" alt="SVVV Logo">
      </div>

      <div class="cover-bottom">
        <div class="cover-inst">DEPARTMENT OF ARTIFICIAL INTELLIGENCE &amp; DATA SCIENCE</div>
        <div class="cover-inst">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
        <div class="cover-inst">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE</div>
        <div class="cover-session">JUL-DEC-2026</div>
      </div>
    </div>
  </div>

  <!-- ==================== PAGE 2: DOCUMENT CONTROL & TOC ==================== -->
  <div class="page-box" id="page-2">
    <div class="running-header">IEEE-830 SOFTWARE REQUIREMENTS SPECIFICATION (SRS) | NTRIP RTK CORRECTION PLATFORM</div>
    <div class="page-content">
      <div style="text-align: center; font-weight: bold; font-size: 12pt; margin-bottom: 8pt;">
        DOCUMENT CONTROL &amp; TABLE OF CONTENTS
      </div>

      <table class="spec-table">
        <thead>
          <tr>
            <th style="width: 12%;">Version</th>
            <th style="width: 18%;">Date</th>
            <th style="width: 25%;">Author(s)</th>
            <th>Description of Changes</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="text-align: center; font-weight: bold;">1.0</td>
            <td>July 2026</td>
            <td>Ashwatth, Aman, Ashutosh</td>
            <td>Initial baseline SRS drafted during Phase 1 (Weeks 1–2). System boundaries defined.</td>
          </tr>
          <tr>
            <td style="text-align: center; font-weight: bold;">1.1</td>
            <td>August 2026</td>
            <td>Ashwatth, Aman, Ashutosh</td>
            <td>Added RTCM3 streaming parser specifications, CRC-24Q parity rules &amp; RS-232 serial UART ingestion constraints.</td>
          </tr>
          <tr>
            <td style="text-align: center; font-weight: bold;">2.0</td>
            <td>September 2026</td>
            <td>Ashwatth, Aman, Ashutosh</td>
            <td>Finalized WebSocket telemetry contracts, SQLite WAL schema, dual-token JWT security &amp; NFR SLA targets.</td>
          </tr>
        </tbody>
      </table>

      <table class="spec-table" style="margin-top: 10pt;">
        <thead>
          <tr>
            <th style="width: 38%;">SRS Section</th>
            <th>Covered Specifications</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold;">1. INTRODUCTION</td>
            <td>1.1 Purpose, 1.2 Scope, 1.3 Definitions, Acronyms &amp; Abbreviations, 1.4 References, 1.5 Overview</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">2. OVERALL DESCRIPTION</td>
            <td>2.1 Product Perspective, 2.2 Product Functions, 2.3 User Classes &amp; Characteristics, 2.4 Operating Environment, 2.5 Design &amp; Implementation Constraints, 2.6 Assumptions &amp; Dependencies</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">3. EXTERNAL INTERFACE REQUIREMENTS</td>
            <td>3.1 User Interfaces (UI), 3.2 Hardware Interfaces, 3.3 Software Interfaces, 3.4 Communications Interfaces</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">4. SYSTEM FEATURES &amp; FUNCTIONAL REQUIREMENTS</td>
            <td>4.1 Multi-Tenant Auth &amp; RBAC (FR-AUTH), 4.2 Core NTRIP Caster Engine (FR-CASTER), 4.3 Autonomous NTRIP Server (FR-SERVER), 4.4 High-Precision NTRIP Client (FR-CLIENT), 4.5 RTCM3 Frame Decoder &amp; CRC-24Q (FR-DECODER), 4.6 Live WebSocket Telemetry &amp; Logging (FR-TELEMETRY)</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">5. NON-FUNCTIONAL REQUIREMENTS</td>
            <td>5.1 Performance &amp; Latency, 5.2 Security &amp; Cryptography, 5.3 Reliability &amp; High Availability, 5.4 Scalability &amp; Maintainability</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">6. DATA DICTIONARY &amp; STATE MACHINE</td>
            <td>6.1 Core SQLite Database Tables Data Dictionary, 6.2 Mountpoint &amp; Client Lifecycle Finite State Machine (FSM)</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="running-footer">Department of AI &amp; Data Science • SVIIT – Shri Vaishnav Vidyapeeth Vishwavidyalaya, Indore</div>
  </div>

  <!-- ==================== PAGE 3: INTRODUCTION & PRODUCT PERSPECTIVE ==================== -->
  <div class="page-box" id="page-3">
    <div class="running-header">IEEE-830 SOFTWARE REQUIREMENTS SPECIFICATION (SRS) | NTRIP RTK CORRECTION PLATFORM</div>
    <div class="page-content">
      <h2 class="section-heading">1. INTRODUCTION</h2>
      <h3 class="sub-heading">1.1 Purpose</h3>
      <p>
        This Software Requirements Specification (SRS) defines the complete functional, non-functional, architectural, and interface requirements for the "NTRIP Caster, NTRIP Client, and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception" (Project ID: NTRIP-RTK-2026). It serves as the authoritative technical contract for software engineers, embedded hardware specialists, QA evaluators, and faculty supervisors throughout the development lifecycle.
      </p>

      <h3 class="sub-heading">1.2 Scope</h3>
      <p>
        The product is a full-stack, standards-compliant differential GNSS correction infrastructure operating on Python 3.13 and React 18. It automates the end-to-end delivery of high-precision RTCM3 differential observations—from base station hardware ingestion over RS-232 serial UART or synthetic laboratory simulation, through an asynchronous multi-client TCP caster on port 2101, to authenticated field rovers and an interactive WebSocket telemetry dashboard.
      </p>

      <h3 class="sub-heading">1.3 Definitions, Acronyms, and Abbreviations</h3>
      <table class="spec-table">
        <thead>
          <tr>
            <th style="width: 25%;">Acronym / Term</th>
            <th>Definition &amp; Context</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold;">GNSS / RTK</td>
            <td>Global Navigation Satellite Systems (GPS, GLONASS, Galileo, BeiDou) / Real-Time Kinematic carrier-phase positioning yielding centimeter precision.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">NTRIP</td>
            <td>Networked Transport of RTCM via Internet Protocol (RTCM 10410.1) – application-level protocol encapsulating differential GNSS correction streams over TCP/IP.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">RTCM3 / CRC-24Q</td>
            <td>Radio Technical Commission for Maritime Services standard 10403.3 binary frame format protected by a 24-bit Qualcomm cyclic redundancy check parity.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">NMEA-0183 / GGA</td>
            <td>National Marine Electronics Association standard specification for rover position strings transmitting latitude, longitude, and elevation back to the caster.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">WGS84 / ECEF</td>
            <td>World Geodetic System 1984 ellipsoid and Earth-Centered Earth-Fixed cartesian coordinate frames utilized for antenna baseline computations.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">JWT / WSS</td>
            <td>JSON Web Token stateless session bearer / WebSocket Secure bi-directional persistent duplex channel for sub-second telemetry broadcasting.</td>
          </tr>
        </tbody>
      </table>

      <h3 class="sub-heading">1.4 References &amp; 1.5 Overview</h3>
      <p>
        This document conforms to IEEE Std 830-1998 and references RTCM Standard 10410.1 (NTRIP v2.0) and RTCM Standard 10403.3. Section 2 defines user personas and system perspective; Section 3 specifies external hardware/software interfaces; Section 4 details numbered functional requirements; Section 5 defines quantitative non-functional SLAs; and Section 6 presents the data dictionary and finite state machine.
      </p>

      <h2 class="section-heading">2. OVERALL DESCRIPTION</h2>
      <h3 class="sub-heading">2.1 Product Perspective &amp; 2.2 Product Functions</h3>
      <p>
        The platform operates as a decoupled, multi-tiered real-time system: (1) Core TCP Caster managing concurrent server ingestion and client broadcast on port 2101, (2) Streaming RTCM3 decoder validating frames and CRC-24Q checksums, (3) Autonomous NTRIP Server sustaining base receiver links, (4) Authenticated NTRIP Client streaming corrections to field rovers, and (5) Web/Mobile Dashboard propagating live metrics via WebSockets.
      </p>
    </div>
    <div class="running-footer">Department of AI &amp; Data Science • SVIIT – Shri Vaishnav Vidyapeeth Vishwavidyalaya, Indore</div>
  </div>

  <!-- ==================== PAGE 4: USER CLASSES, ENVIRONMENT & EXTERNAL UI ==================== -->
  <div class="page-box" id="page-4">
    <div class="running-header">IEEE-830 SOFTWARE REQUIREMENTS SPECIFICATION (SRS) | NTRIP RTK CORRECTION PLATFORM</div>
    <div class="page-content">
      <h3 class="sub-heading">2.3 User Classes and Characteristics</h3>
      <table class="spec-table">
        <thead>
          <tr>
            <th style="width: 28%;">User Persona</th>
            <th style="width: 22%;">Privilege Level</th>
            <th>Primary Responsibilities &amp; System Interactions</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold;">System Administrator</td>
            <td>Super-Admin (Level 4)</td>
            <td>Configures TCP ports, creates and revokes mountpoint credentials, monitors server resource consumption, inspects audit logs, manages user permissions.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Base Station Operator</td>
            <td>Source Provider (Level 3)</td>
            <td>Connects physical GNSS base receivers or simulation feeds to the caster via NTRIP Server, broadcasts RTCM3 corrections, monitors uplink integrity.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Field Rover Surveyor</td>
            <td>Client Subscriber (Level 2)</td>
            <td>Connects mobile rover equipment, discovers active mountpoints from sourcetable, transmits NMEA GGA coordinates, receives differential corrections.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Academic Researcher</td>
            <td>Analyst (Level 2)</td>
            <td>Executes synthetic RTCM3 baseline generation, replays recorded multi-constellation binaries, analyzes packet loss, exports session logs for research.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Public Viewer</td>
            <td>Guest (Level 1)</td>
            <td>Inspects public caster sourcetable, reviews active mountpoint availability, views general network status without administrative privileges.</td>
          </tr>
        </tbody>
      </table>

      <h3 class="sub-heading">2.4 Operating Environment, Constraints &amp; Assumptions</h3>
      <p>
        <b>Client Environment:</b> Modern web browsers (Chrome 115+, Edge, Firefox, Safari) and mobile viewports supporting WebSocket connections and HTML5 Canvas/Leaflet mapping.
      </p>
      <p>
        <b>Server Environment:</b> Linux (Ubuntu 22.04 LTS) or Windows 10/11 running Python 3.13, Asyncio, and FastAPI. Hardware interfaces require standard RS-232/USB serial ports configured for GNSS receiver NMEA/RTCM baud rates (9600 to 115200 bps).
      </p>
      <p>
        <b>Constraints &amp; Assumptions:</b> Network transmission must maintain sub-second correction distribution to prevent rover carrier-phase lock loss; SQLite database operations must enforce Write-Ahead Logging (WAL) to prevent socket thread blocking; physical base stations are assumed to occupy accurately surveyed geodetic coordinates.
      </p>

      <h2 class="section-heading">3. EXTERNAL INTERFACE REQUIREMENTS</h2>
      <table class="spec-table">
        <thead>
          <tr>
            <th style="width: 30%;">Interface Category</th>
            <th>Technical Specification &amp; Protocol Contract</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold;">3.1 User Interfaces (UI)</td>
            <td>
              Responsive React 18 Single Page Application styled with Tailwind CSS and Lucide icons. Includes SystemDashboard with live KPIs, MountpointManager table, ClientSessionViewer with disconnect triggers, RTCMFrameInspector with hex visualization, and an interactive Leaflet map rendering real-time base station and rover coordinates.
            </td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="running-footer">Department of AI &amp; Data Science • SVIIT – Shri Vaishnav Vidyapeeth Vishwavidyalaya, Indore</div>
  </div>

  <!-- ==================== PAGE 5: INTERFACES & FUNCTIONAL REQUIREMENTS ==================== -->
  <div class="page-box" id="page-5">
    <div class="running-header">IEEE-830 SOFTWARE REQUIREMENTS SPECIFICATION (SRS) | NTRIP RTK CORRECTION PLATFORM</div>
    <div class="page-content">
      <table class="spec-table">
        <thead>
          <tr>
            <th style="width: 30%;">Interface Category</th>
            <th>Technical Specification &amp; Protocol Contract</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold;">3.2 Hardware Interfaces</td>
            <td>
              RS-232 / USB Virtual COM port UART interfaces communicating with physical multi-frequency GNSS receivers (e.g., u-blox ZED-F9P, Septentrio, Trimble) at configurable baud rates (default 115200 bps, 8 data bits, no parity, 1 stop bit).
            </td>
          </tr>
          <tr>
            <td style="font-weight: bold;">3.3 Software Interfaces</td>
            <td>
              1) FastAPI v0.115+ REST API engine served by Uvicorn ASGI server.<br>
              2) SQLite 3.45+ with WAL mode accessed via SQLAlchemy Async ORM.<br>
              3) PySerial 3.5 for serial UART receiver communications.<br>
              4) Leaflet.js v1.9+ with OpenStreetMap tiles for geographic map rendering.
            </td>
          </tr>
          <tr>
            <td style="font-weight: bold;">3.4 Communications Interfaces</td>
            <td>
              1) NTRIP v1.0 and v2.0 protocols over raw TCP/IP on port 2101.<br>
              2) Bi-directional WebSockets over WSS for sub-second telemetry broadcasting.<br>
              3) RESTful JSON administration endpoints over HTTPS (Port 8000).
            </td>
          </tr>
        </tbody>
      </table>

      <h2 class="section-heading">4. SYSTEM FEATURES &amp; FUNCTIONAL REQUIREMENTS</h2>
      <table class="spec-table">
        <thead>
          <tr>
            <th style="width: 18%;">Req. ID</th>
            <th style="width: 27%;">Feature Name</th>
            <th>Detailed Functional Requirement Specification</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-AUTH-01</td>
            <td>User Registration &amp; Hashing</td>
            <td>The system shall register administrative and surveyor accounts, hashing passwords using Bcrypt with 12 salt rounds prior to SQLite persistence.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-AUTH-02</td>
            <td>Dual-Token JWT Session</td>
            <td>The system shall issue a 15-minute access JWT and a 7-day HTTP-only refresh cookie, enabling transparent Axios token renewal on HTTP 401.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-AUTH-03</td>
            <td>NTRIP Basic Authentication</td>
            <td>The Caster shall authenticate incoming NTRIP source uplinks and rover client subscriptions against stored mountpoint credentials using HTTP Basic Auth.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-CASTER-01</td>
            <td>Sourcetable Generation</td>
            <td>The Caster shall dynamically generate an RTCM 10410.1 compliant sourcetable containing STR, CAS, and NET records upon receiving an unauthenticated HTTP GET.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-CASTER-02</td>
            <td>Multi-Client Broadcasting</td>
            <td>The Caster shall broadcast incoming RTCM3 frames to multiple simultaneous subscribers connected to the same mountpoint using non-blocking asyncio queues.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-CASTER-03</td>
            <td>Dynamic Mountpoint Lifecycle</td>
            <td>The system shall automatically register mountpoints upon valid server connection and purge inactive mountpoints upon socket disconnection.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-SERVER-01</td>
            <td>Hardware &amp; Simulator Ingestion</td>
            <td>The NTRIP Server shall ingest raw RTCM3 streams from physical serial UART receivers or laboratory synthetic/replay generators without data loss.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-SERVER-02</td>
            <td>Automatic Reconnection</td>
            <td>The NTRIP Server shall detect TCP socket drops and execute automated exponential backoff reconnection (1s, 2s, 4s, up to 30s max interval).</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-CLIENT-01</td>
            <td>Mountpoint Discovery</td>
            <td>The NTRIP Client shall query the caster's sourcetable, parse available streams, and allow automated or manual selection of the optimal correction source.</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="running-footer">Department of AI &amp; Data Science • SVIIT – Shri Vaishnav Vidyapeeth Vishwavidyalaya, Indore</div>
  </div>

  <!-- ==================== PAGE 6: FUNCTIONAL CONT., NFR & DATA DICT INTRO ==================== -->
  <div class="page-box" id="page-6">
    <div class="running-header">IEEE-830 SOFTWARE REQUIREMENTS SPECIFICATION (SRS) | NTRIP RTK CORRECTION PLATFORM</div>
    <div class="page-content">
      <table class="spec-table">
        <thead>
          <tr>
            <th style="width: 18%;">Req. ID</th>
            <th style="width: 27%;">Feature Name</th>
            <th>Detailed Functional Requirement Specification</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-CLIENT-02</td>
            <td>NMEA GGA Position Feedback</td>
            <td>The Client shall periodically transmit standard NMEA-0183 GGA position strings to the caster to support Virtual Reference Station (VRS) workflows.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-DECODER-01</td>
            <td>Streaming Frame Parser</td>
            <td>The decoder shall synchronize on 0xD3 preambles, extract 10-bit payload lengths, and classify RTCM message types (1004, 1005, 1074–1084 MSM4).</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-DECODER-02</td>
            <td>CRC-24Q Parity Check</td>
            <td>The decoder shall compute a 24-bit Qualcomm CRC-24Q checksum over each received frame and discard corrupted packets before client distribution.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-TELEMETRY-01</td>
            <td>Live WebSocket Telemetry</td>
            <td>The backend shall broadcast sub-second throughput (bytes/sec), packet counts, active client sessions, and coordinates to connected dashboards via WebSockets.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">FR-TELEMETRY-02</td>
            <td>Audit Logging &amp; Export</td>
            <td>The system shall record time-tagged system events, authentication attempts, and socket disconnections, providing CSV and JSON export capabilities.</td>
          </tr>
        </tbody>
      </table>

      <h2 class="section-heading">5. NON-FUNCTIONAL REQUIREMENTS (NFR)</h2>
      <table class="spec-table">
        <thead>
          <tr>
            <th style="width: 20%;">NFR ID</th>
            <th style="width: 28%;">Quality Attribute</th>
            <th>Quantitative Target &amp; Verification Standard</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold; text-align: center;">NFR-PERF-01</td>
            <td>Distribution Latency</td>
            <td>The Caster shall forward RTCM3 packets from server socket to client sockets within 100 milliseconds under 95th percentile load conditions.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">NFR-PERF-02</td>
            <td>WebSocket Broadcast Delay</td>
            <td>Telemetry metrics shall update the connected web dashboard within 150 milliseconds of database or socket state mutation.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">NFR-SEC-01</td>
            <td>Transport Security &amp; Auth</td>
            <td>All web administrative traffic shall enforce TLS 1.3 / HTTPS; passwords hashed with Bcrypt (12 rounds); caster sockets protected by HTTP Basic Auth.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">NFR-SEC-02</td>
            <td>Data Integrity Hardening</td>
            <td>Corrupted RTCM frames shall be rejected with 100% precision via CRC-24Q parity validation; REST endpoints protected against SQL injection via ORM parameterization.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">NFR-REL-01</td>
            <td>System Availability SLA</td>
            <td>The platform shall maintain >= 99.9% uptime during operational testing, recovering from server disconnects automatically without requiring process restarts.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">NFR-SCAL-01</td>
            <td>Concurrent Scalability</td>
            <td>Asynchronous non-blocking I/O shall support at least 1,000 concurrent rover client connections per server instance without thread starvation.</td>
          </tr>
          <tr>
            <td style="font-weight: bold; text-align: center;">NFR-MAINT-01</td>
            <td>Code Quality &amp; Test Coverage</td>
            <td>All networking, decoding, and REST modules shall achieve 100% pass rates across automated Pytest unit and integration test suites.</td>
          </tr>
        </tbody>
      </table>

      <h2 class="section-heading">6. DATA DICTIONARY &amp; FINITE STATE MACHINE</h2>
      <p>
        The persistence architecture utilizes SQLite configured under Write-Ahead Logging (WAL) mode. The following tables formalize core database entities and system lifecycle transitions.
      </p>
    </div>
    <div class="running-footer">Department of AI &amp; Data Science • SVIIT – Shri Vaishnav Vidyapeeth Vishwavidyalaya, Indore</div>
  </div>

  <!-- ==================== PAGE 7: DATA DICTIONARY & STATE MACHINE TABLES ==================== -->
  <div class="page-box" id="page-7">
    <div class="running-header">IEEE-830 SOFTWARE REQUIREMENTS SPECIFICATION (SRS) | NTRIP RTK CORRECTION PLATFORM</div>
    <div class="page-content">
      <h3 class="sub-heading">6.1 Core SQLite Database Tables Data Dictionary</h3>
      <table class="spec-table">
        <thead>
          <tr>
            <th style="width: 18%;">Table Name</th>
            <th style="width: 38%;">Primary Attributes &amp; Data Types</th>
            <th>Architectural &amp; Persistence Role</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold;">users</td>
            <td>id (INTEGER PK), username (VARCHAR UNIQUE), password_hash (VARCHAR), role (VARCHAR), created_at (DATETIME)</td>
            <td>Stores administrative and field surveyor credentials with Bcrypt password hashes and RBAC privilege roles.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">mountpoints</td>
            <td>id (INTEGER PK), name (VARCHAR UNIQUE), format (VARCHAR), carrier (INTEGER), nav_system (VARCHAR), latitude (FLOAT), longitude (FLOAT), is_active (BOOLEAN)</td>
            <td>Stores registered NTRIP mountpoint streams, geodetic coordinates, RTCM formats, and active broadcast status.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">sessions</td>
            <td>id (INTEGER PK), session_id (VARCHAR UNIQUE), client_ip (VARCHAR), mountpoint (VARCHAR), connected_at (DATETIME), bytes_sent (INTEGER)</td>
            <td>Tracks active and historical NTRIP client/server connection sessions, IP addresses, and transmitted bandwidth.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">rtcm_stats</td>
            <td>id (INTEGER PK), mountpoint (VARCHAR), msg_type (INTEGER), count (INTEGER), last_seen (DATETIME), crc_errors (INTEGER)</td>
            <td>Aggregates per-mountpoint RTCM3 frame statistics, message types (1004, 1005, MSM4), and parity error counts.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">system_events</td>
            <td>id (INTEGER PK), timestamp (DATETIME), event_type (VARCHAR), level (VARCHAR), description (TEXT), source_ip (VARCHAR)</td>
            <td>Maintains immutable time-tagged audit trails of authentication events, socket drops, and administrative operations.</td>
          </tr>
        </tbody>
      </table>

      <h3 class="sub-heading">6.2 Mountpoint &amp; Client Lifecycle Finite State Machine (FSM)</h3>
      <table class="spec-table">
        <thead>
          <tr>
            <th style="width: 16%;">From State</th>
            <th style="width: 18%;">Event / Trigger</th>
            <th style="width: 26%;">Guard Condition</th>
            <th style="width: 18%;">To State</th>
            <th>System Behavior</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold;">DISCONNECTED</td>
            <td>Initiate Source TCP</td>
            <td>Valid IP &amp; Port 2101</td>
            <td>AUTHENTICATING</td>
            <td>Socket opens; client transmits HTTP SOURCE request with Basic Auth credentials.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">AUTHENTICATING</td>
            <td>Verify Credentials</td>
            <td>Credentials Match DB &amp; Mountpoint Available</td>
            <td>STREAMING</td>
            <td>Caster responds with <code>ICY 200 OK</code>; registers mountpoint in sourcetable; starts ingestion loop.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">AUTHENTICATING</td>
            <td>Invalid Password</td>
            <td>Credentials Mismatch</td>
            <td>DISCONNECTED</td>
            <td>Caster sends <code>HTTP/1.1 401 Unauthorized</code>; logs security event; terminates TCP socket.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">STREAMING</td>
            <td>Binary RTCM3 Ingest</td>
            <td>Preamble == 0xD3 &amp; CRC-24Q Valid</td>
            <td>STREAMING</td>
            <td>Frames decoded, statistics incremented, binary payload dispatched to subscriber queues.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">STREAMING</td>
            <td>Network Interruption</td>
            <td>Socket Read Timeout &gt; 15s</td>
            <td>RECONNECTING</td>
            <td>Caster unregisters mountpoint, purges subscriber queues; Server initiates backoff timer (1s..30s).</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">RECONNECTING</td>
            <td>Backoff Timer Expired</td>
            <td>Retry Count &lt; Max Retries</td>
            <td>AUTHENTICATING</td>
            <td>Server re-establishes TCP socket and resubmits credentials to resume broadcast.</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="running-footer">Department of AI &amp; Data Science • SVIIT – Shri Vaishnav Vidyapeeth Vishwavidyalaya, Indore</div>
  </div>

</body>
</html>
"""

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Written SRS HTML to: {HTML_PATH}")

cmd = [
    EDGE_PATH,
    "--headless=new",
    "--disable-gpu",
    "--no-pdf-header-footer",
    "--virtual-time-budget=3000",
    f"--print-to-pdf={PDF_PATH}",
    HTML_PATH
]

print(f"Executing: {' '.join(cmd)}")
res = subprocess.run(cmd, capture_output=True, text=True)
print(f"Return code: {res.returncode}")

if os.path.exists(PDF_PATH):
    reader = pypdf.PdfReader(PDF_PATH)
    print(f"Successfully generated SRS PDF: {PDF_PATH}")
    print(f"Total Page Count: {len(reader.pages)}")
    for i, p in enumerate(reader.pages):
        print(f"  Page {i+1} characters: {len(p.extract_text())}")
else:
    print("ERROR: SRS PDF not generated!")
