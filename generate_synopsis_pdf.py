"""
Script to generate exact 4-page Major Project Synopsis PDF
matching AICTE_Portal_Major_Project_Synopsis.pdf layout, typography, and structure.
"""

import os
import subprocess
import base64
import pypdf

WORKSPACE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(WORKSPACE_DIR, "MAJOR_PROJECT_SYNOPSIS.html")
PDF_PATH = os.path.join(WORKSPACE_DIR, "NTRIP_Major_Project_Synopsis.pdf")
MD_PATH = os.path.join(WORKSPACE_DIR, "MAJOR_PROJECT_SYNOPSIS.md")
EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
LOGO_PATH = os.path.join(WORKSPACE_DIR, "svvv_logo.png")

with open(LOGO_PATH, "rb") as f:
    logo_b64 = base64.b64encode(f.read()).decode("utf-8")

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Major Project Synopsis - NTRIP RTK Correction Platform</title>
  <style>
    @page {{
      size: 210mm 297mm;
      margin: 15mm 24mm 15mm 24mm;
    }}

    * {{
      box-sizing: border-box;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}

    body {{
      font-family: 'Times New Roman', Times, serif;
      font-size: 11.8pt;
      line-height: 1.31;
      color: #000000;
      background: #ffffff;
      margin: 0;
      padding: 0;
      text-align: justify;
    }}

    .page {{
      page-break-after: always;
      break-after: page;
      display: block;
      height: 266mm;
      overflow: hidden;
    }}

    .page:last-child {{
      page-break-after: auto;
      break-after: auto;
      height: auto;
    }}

    /* Institutional Header for Pages 2, 3, 4 */
    .inst-header {{
      text-align: center;
      margin-bottom: 11pt;
    }}

    .inst-header .inst-title {{
      font-size: 10.5pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 2pt 0;
      line-height: 1.2;
    }}

    .inst-header .dept-title {{
      font-size: 10pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0;
      line-height: 1.2;
    }}

    /* Section Headings */
    h2.section-heading {{
      font-size: 12pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 8pt 0 2pt 0;
      text-align: left;
    }}

    h2.abstract-heading {{
      font-size: 12pt;
      font-weight: bold;
      margin: 0 0 2pt 0;
      text-align: left;
    }}

    /* Body Paragraphs */
    p {{
      margin: 0 0 4.5pt 0;
      text-indent: 25pt;
      text-align: justify;
    }}

    /* Bullet Points */
    .bullet-item {{
      margin: 0 0 3.5pt 0;
      text-align: justify;
      line-height: 1.30;
      padding-left: 18pt;
      text-indent: -18pt;
    }}

    /* References */
    .reference-item {{
      margin-bottom: 4pt;
      font-size: 11.5pt;
      line-height: 1.28;
      text-align: justify;
      padding-left: 22pt;
      text-indent: -22pt;
    }}

    /* Cover Page Specific Styling */
    .cover-container {{
      text-align: center;
      padding: 4mm 0 0 0;
    }}

    .synopsis-title {{
      font-size: 16pt;
      font-weight: bold;
      margin: 0 0 4pt 0;
    }}

    .synopsis-on {{
      font-size: 13pt;
      font-style: italic;
      margin: 0 0 8pt 0;
    }}

    .project-name {{
      font-size: 15pt;
      font-weight: bold;
      text-transform: uppercase;
      line-height: 1.32;
      margin: 0 auto 14pt auto;
      max-width: 92%;
    }}

    .degree-phrase {{
      font-size: 12pt;
      margin: 0 0 2pt 0;
    }}

    .degree-of {{
      font-size: 12pt;
      margin: 0 0 4pt 0;
    }}

    .degree-title {{
      font-size: 13pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 2pt 0;
    }}

    .degree-in {{
      font-size: 12pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 2pt 0;
    }}

    .branch-title {{
      font-size: 12.5pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 2pt 0;
    }}

    .specialization-title {{
      font-size: 12.5pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 14pt 0;
    }}

    .submitted-by {{
      font-size: 12pt;
      font-weight: bold;
      margin: 0 0 4pt 0;
    }}

    .student-item {{
      font-size: 12pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 3pt 0;
    }}

    .guidance-by {{
      font-size: 12pt;
      font-style: italic;
      margin: 10pt 0 3pt 0;
    }}

    .guide-name {{
      font-size: 12.5pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 2pt 0;
    }}

    .guide-desig {{
      font-size: 11.5pt;
      margin: 0 0 10pt 0;
    }}

    .logo-container {{
      margin: 2pt 0 10pt 0;
    }}

    .logo-container img {{
      height: 68px;
      width: auto;
    }}

    .dept-footer {{
      font-size: 12pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 2pt 0;
    }}

    .inst-footer {{
      font-size: 12pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 2pt 0;
    }}

    .univ-footer {{
      font-size: 12pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 2pt 0;
    }}

    .session-footer {{
      font-size: 12pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0;
    }}
  </style>
</head>
<body>

  <!-- ==================== PAGE 1: TITLE PAGE ==================== -->
  <div class="page" id="page-1">
    <div class="cover-container">
      <div class="synopsis-title">Major Project Synopsis</div>
      <div class="synopsis-on">on</div>
      <div class="project-name">
        DEVELOPMENT OF NTRIP CASTER, NTRIP CLIENT AND NTRIP SERVER ON WEB/MOBILE PLATFORM FOR RTK CORRECTION TRANSMISSION AND RECEPTION
      </div>
      <div class="degree-phrase">In partial fulfillment of requirements for the degree</div>
      <div class="degree-of">of</div>
      <div class="degree-title">BACHELOR OF TECHNOLOGY</div>
      <div class="degree-in">IN</div>
      <div class="branch-title">COMPUTER SCIENCE & ENGINEERING</div>
      <div class="specialization-title">(ARTIFICIAL INTELLIGENCE AND DATA SCIENCE)</div>

      <div class="submitted-by">Submitted by:</div>
      <div class="student-item">ASHWATTH KUMBHKAR [23100BTCSAII14274]</div>
      <div class="student-item">AMAN GOUD [23100BTCSAII14265]</div>
      <div class="student-item">ASHUTOSH SENGAR [23100BTCSAII14273]</div>

      <div class="guidance-by">Under the guidance of</div>
      <div class="guide-name">PROF. JUHI SHRIVASTAVA</div>
      <div class="guide-desig">Assistant Professor, Department of AI & Data Science</div>

      <div class="logo-container">
        <img src="data:image/png;base64,{logo_b64}" alt="SVVV Logo">
      </div>

      <div class="dept-footer">DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE</div>
      <div class="inst-footer">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
      <div class="univ-footer">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE</div>
      <div class="session-footer">JUL-DEC-2026</div>
    </div>
  </div>

  <!-- ==================== PAGE 2 ==================== -->
  <div class="page" id="page-2">
    <div class="inst-header">
      <div class="inst-title">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
      <div class="dept-title">DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE</div>
    </div>

    <h2 class="abstract-heading">Abstract</h2>
    <p>
      Global Navigation Satellite Systems (GNSS) are fundamental to modern positioning, navigation, and timing infrastructure. However, standalone GNSS receivers suffer from atmospheric delays (ionospheric and tropospheric refraction), satellite orbital errors, and clock drifts, limiting precision to several meters. Real-Time Kinematic (RTK) positioning overcomes these limits by utilizing carrier-phase differential observations transmitted from a reference base station to mobile rover receivers, achieving centimeter-level accuracy. Networked Transport of RTCM via Internet Protocol (NTRIP) is the international standard protocol (RTCM 10410.1) for disseminating differential GNSS corrections over wireless IP networks.
    </p>
    <p>
      This Major Project delivers an end-to-end, production-grade NTRIP Caster, NTRIP Server, and NTRIP Client ecosystem engineered on asynchronous Python and a responsive React web/mobile platform. The proposed system features an asynchronous multi-client NTRIP Caster supporting sourcetable generation, Basic authentication, dynamic mountpoint management, and RTCM3 binary broadcasting with CRC-24Q parity validation. The autonomous NTRIP Server ingests real-time RTCM3 corrections from physical GNSS hardware via RS-232 serial UART or laboratory simulators, sustaining persistent caster sessions with automatic backoff reconnection. The accompanying NTRIP Client discovers mountpoints, streams corrections, and feeds a simulated RTK rover engine. Real-time telemetry, session metrics, packet statistics, and geospatial coordinates are propagated via WebSockets to an interactive React-Leaflet dashboard, providing a complete RTK platform for academic and commercial deployments.
    </p>

    <h2 class="section-heading">1. INTRODUCTION</h2>
    <p>
      Precision geospatial positioning is indispensable across modern technology domains, including autonomous navigation, unmanned aerial vehicle (UAV) surveying, precision agriculture, and structural deformation monitoring [1], [2]. While consumer satellite receivers provide meter-level accuracy, centimeter-level precision requires differential carrier-phase processing through RTK algorithms [3], broadcasting corrections from surveyed base stations to rovers with sub-second latency in RTCM3 binary format.
    </p>
    <p>
      Historically, RTK correction transmission relied on short-range UHF/VHF radio modems, which are constrained by line-of-sight propagation, licensing restrictions, and limited operational radii [4]. The NTRIP standard resolved these constraints by encapsulating RTCM streams over standard TCP/IP protocols using HTTP/1.1 semantics, enabling correction dissemination over cellular (4G/5G) and Wi-Fi networks [5]. However, existing caster implementations (e.g., legacy BKG NtripBroadcaster or proprietary commercial platforms) are closed-source, expensive, or built on outdated codebases lacking modern REST APIs, real-time WebSocket telemetry, interactive maps, and modular extensibility [6]. This project bridges that gap by delivering an asynchronous, open-source NTRIP architecture integrated with a responsive web dashboard.
    </p>

    <h2 class="section-heading">2. PROBLEM DOMAIN</h2>
    <p>
      Modern high-precision positioning workflows face four core operational bottlenecks: (1) high financial barriers and proprietary lock-in imposed by commercial GNSS correction networks, (2) lack of transparent, real-time telemetry for monitoring RTCM stream health and client sessions, (3) brittle connection handling in legacy casters during intermittent cellular coverage, and (4) absence of hardware-independent simulation environments for academic validation without costly multi-frequency GNSS hardware. To eliminate these challenges, the proposed work defines the following objectives:
    </p>
  </div>

  <!-- ==================== PAGE 3 ==================== -->
  <div class="page" id="page-3">
    <div class="inst-header">
      <div class="inst-title">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
      <div class="dept-title">DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE</div>
    </div>

    <div class="bullet-item">&bull;&nbsp;Design and implement an asynchronous Python-based NTRIP Caster adhering to the RTCM 10410.1 standard, supporting sourcetable negotiation, dynamic mountpoints, and multi-client RTCM3 broadcasting.</div>
    <div class="bullet-item">&bull;&nbsp;Build an autonomous NTRIP Server capable of ingesting raw RTCM3 streams from physical GNSS serial UART receivers or simulated sources with automatic exponential backoff reconnection.</div>
    <div class="bullet-item">&bull;&nbsp;Implement an authenticated NTRIP Client that queries casters, parses sourcetables, streams differential corrections, and computes simulated rover RTK trajectory solutions.</div>
    <div class="bullet-item">&bull;&nbsp;Engineer a full-stack telemetry and management dashboard using FastAPI, SQLite, WebSockets, and React 18 for live map visualization, packet inspection, and system logging.</div>

    <h2 class="section-heading">3. SOLUTION DOMAIN</h2>
    <p>
      The proposed solution adopts a Clean Layered Architecture separating Presentation (React 18 SPA &amp; FastAPI REST/WebSocket controllers), Application Telemetry Services (RTCMFrameDecoder &amp; MountpointManager), Domain Models (SQLAlchemy session and mountpoint schemas), and Infrastructure Sockets (Asyncio TCP Caster, PySerial UART). Security is enforced via stateless JSON Web Tokens (15-minute access tokens paired with secure HTTP-only refresh cookies), Bcrypt password hashing (12 salt rounds), CORS middleware, and strict Role-Based Access Control (RBAC) route guards.
    </p>
    <p>
      In the SQLite relational database, Mountpoints, Sessions, SystemEvents, and RTCMStatistics are persisted under Write-Ahead Logging (WAL) for concurrent read-write performance without socket blocking. During transmission, an asynchronous parser synchronizes on 0xD3 preambles, extracts 10-bit payload lengths, decodes standard RTCM messages (1004 GPS L1/L2, 1005 antenna reference, 1074-1084 MSM4 GPS/GLONASS), and validates 24-bit Qualcomm CRC-24Q parity checksums. Clients subscribe to mountpoints via isolated asyncio ring buffers, isolating slow mobile clients from upstream throughput and preventing backpressure degradation. An event-driven telemetry bridge broadcasts sub-second packet rates, throughput, and geodetic coordinates to connected web dashboards via WebSockets. For hardware-independent validation, dual-mode RTCM3 generators simulate WGS84 trajectory baselines and replay recorded multi-constellation binaries, ensuring complete laboratory reproducibility.
    </p>

    <h2 class="section-heading">4. SYSTEM DOMAIN</h2>
    <p>
      The platform is engineered using modern open-source technologies selected for asynchronous concurrency, low latency, and cross-platform portability. Frontend: React.js 18, Vite, Tailwind CSS, Lucide Icons, and Leaflet with React-Leaflet for interactive geographic positioning maps, deployed on Nginx/Vercel. Backend: Python 3.13, Asyncio for non-blocking TCP socket networking on port 2101, FastAPI and Uvicorn for REST APIs, PySerial for RS-232/USB hardware GNSS receiver integration, and PyJWT for stateless authentication. Database: SQLite with WAL mode and SQLAlchemy Async ORM for session logging and mountpoint metadata persistence. DevOps &amp; QA: Git/GitHub, Pytest, Pytest-Asyncio, and Docker containerization. Development and hardware testing are conducted on systems equipped with an Intel Core i5/i7 processor, 16 GB RAM, 512 GB SSD, running Windows 11 / Ubuntu 22.04 LTS.
    </p>

    <h2 class="section-heading" style="margin-top: 8pt;">5. APPLICATION DOMAIN</h2>
  </div>

  <!-- ==================== PAGE 4 ==================== -->
  <div class="page" id="page-4">
    <div class="inst-header">
      <div class="inst-title">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
      <div class="dept-title">DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE</div>
    </div>

    <p>
      The primary application domain encompasses high-precision civilian and industrial positioning workflows, including precision agriculture (autonomous tractor autosteer, variable-rate fertilizer application), geodetic land surveying, unmanned aerial vehicle (UAV) photogrammetry and LiDAR mapping, and autonomous mobile robotics. Secondary users include civil infrastructure deformation monitoring (dams, bridges, and high-rise structures), open-pit mining fleet navigation, and port container automation. Beyond commercial deployment, the modular architecture serves as an open educational and research testbed for academic institutions investigating GNSS atmospheric modeling, multi-constellation positioning algorithms, and low-cost RTK rover receiver development.
    </p>

    <h2 class="section-heading">6. EXPECTED OUTCOME</h2>
    <div class="bullet-item">&bull;&nbsp;A fully operational, standards-compliant NTRIP Caster supporting dynamic mountpoints, authentication, and multi-client concurrent RTCM3 stream distribution.</div>
    <div class="bullet-item">&bull;&nbsp;An autonomous NTRIP Server with hardware serial UART and laboratory simulation interfaces, featuring automatic fault recovery and exponential backoff reconnection.</div>
    <div class="bullet-item">&bull;&nbsp;A feature-complete NTRIP Client providing mountpoint discovery, RTCM3 stream reception, and simulated RTK rover positioning calculations.</div>
    <div class="bullet-item">&bull;&nbsp;A responsive web and mobile dashboard featuring live WebSocket telemetry, real-time Leaflet map tracking, RTCM frame inspection, and exportable audit logs.</div>

    <h2 class="section-heading">7. REFERENCES</h2>
    <div class="reference-item">[1] Radio Technical Commission for Maritime Services, "RTCM Standard 10410.1: Networked Transport of RTCM via Internet Protocol (NTRIP) - Version 2.0," RTCM Special Committee No. 104, Arlington, VA, 2011.</div>
    <div class="reference-item">[2] Radio Technical Commission for Maritime Services, "RTCM Standard 10403.3: Differential GNSS (Global Navigation Satellite Systems) Services - Version 3," RTCM Special Committee No. 104, Arlington, VA, 2016.</div>
    <div class="reference-item">[3] P. J. G. Teunissen and O. Montenbruck, Eds., Springer Handbook of Global Navigation Satellite Systems, Cham: Springer International Publishing, 2017.</div>
    <div class="reference-item">[4] G. Weber, L. Gebhard, and H. Stürze, "Networked Transport of RTCM via Internet Protocol (NTRIP) - Data Transfer for Mobile Positioning," in Proceedings of ION GPS/GNSS, Portland, OR, 2003, pp. 248-254.</div>
    <div class="reference-item">[5] BKG (Federal Agency for Cartography and Geodesy), "BNC - BKG Ntrip Client / Caster Documentation and Software Guidelines," Frankfurt, Germany, 2024.</div>
    <div class="reference-item">[6] FastAPI, Python Software Foundation, React 18, and Leaflet.js Official Technical Documentation and Architectural Guidelines, 2026.</div>
  </div>

</body>
</html>
"""

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Written HTML to: {HTML_PATH}")

# Render to PDF using Edge headless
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
    print(f"Successfully generated PDF: {PDF_PATH}")
    print(f"Total Page Count: {len(reader.pages)}")
    for i, p in enumerate(reader.pages):
        print(f"Page {i+1} character count: {len(p.extract_text())}")
else:
    print("ERROR: PDF not generated!")
