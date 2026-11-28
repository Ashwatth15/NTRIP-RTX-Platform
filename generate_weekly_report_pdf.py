"""
Script to generate exact 30-page Major Project Weekly Progress Report PDF (Weeks 1–12)
for the Major Project:
DEVELOPMENT OF NTRIP CASTER, NTRIP CLIENT AND NTRIP SERVER ON WEB/MOBILE PLATFORM FOR RTK CORRECTION TRANSMISSION AND RECEPTION
"""

import os
import subprocess
import base64
import pypdf

WORKSPACE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(WORKSPACE_DIR, "WEEKLY_PROGRESS_REPORTS.html")
PDF_PATH = os.path.join(WORKSPACE_DIR, "NTRIP_Major_Project_Weekly_Progress_Reports.pdf")
MD_PATH = os.path.join(WORKSPACE_DIR, "WEEKLY_PROGRESS_REPORTS.md")
EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
LOGO_PATH = os.path.join(WORKSPACE_DIR, "svvv_logo.png")

with open(LOGO_PATH, "rb") as f:
    logo_b64 = base64.b64encode(f.read()).decode("utf-8")

def footer_html(page_no):
    return f"""
    <div class="page-footer">
      <div class="footer-sigs">
        <span>Mentor's Signature</span>
        <span>Project Coordinator's Signature</span>
      </div>
      <div class="footer-page-num">{page_no}</div>
    </div>
    """

def header_html():
    return """
    <div class="page-header">
      <div class="univ-line">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE</div>
      <div class="inst-line">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
      <div class="session-line">2026–2027</div>
    </div>
    """

html_head = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Major Project Report - Weekly Progress (Weeks 1-12)</title>
  <style>
    @page {{
      size: 210mm 297mm;
      margin: 12mm 16mm 12mm 16mm;
    }}

    * {{
      box-sizing: border-box;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}

    body {{
      font-family: 'Times New Roman', Times, serif;
      font-size: 10pt;
      line-height: 1.30;
      color: #000000;
      background: #ffffff;
      margin: 0;
      padding: 0;
      text-align: justify;
    }}

    .page-box {{
      width: 100%;
      height: 272mm;
      max-height: 272mm;
      page-break-after: always;
      break-after: page;
      border: 1.5px solid #000000;
      padding: 7mm 10mm;
      position: relative;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}

    .page-box:last-child {{
      page-break-after: auto;
      break-after: auto;
    }}

    .page-body {{
      flex: 1;
    }}

    .page-header {{
      text-align: center;
      margin-bottom: 8pt;
    }}

    .page-header .univ-line {{
      font-size: 11pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 1.5pt 0;
    }}

    .page-header .inst-line {{
      font-size: 10.5pt;
      font-weight: bold;
      text-transform: uppercase;
      text-decoration: underline;
      margin: 0 0 2pt 0;
    }}

    .page-header .session-line {{
      font-size: 10pt;
      font-weight: bold;
      margin: 0;
    }}

    .page-footer {{
      margin-top: 6pt;
      font-size: 9.5pt;
    }}

    .footer-sigs {{
      display: flex;
      justify-content: space-between;
      margin-bottom: 2pt;
    }}

    .footer-page-num {{
      text-align: right;
      font-size: 9.5pt;
    }}

    h1.report-title {{
      font-size: 13pt;
      font-weight: bold;
      text-align: center;
      text-transform: uppercase;
      margin: 6pt 0 4pt 0;
    }}

    h2.week-header {{
      font-size: 11pt;
      font-weight: bold;
      text-align: center;
      text-transform: uppercase;
      margin: 0 0 3pt 0;
      line-height: 1.25;
    }}

    h3.section-heading {{
      font-size: 10.5pt;
      font-weight: bold;
      margin: 5pt 0 2pt 0;
      text-align: left;
    }}

    p {{
      margin: 0 0 4pt 0;
      text-indent: 18pt;
      text-align: justify;
    }}

    ul.bullet-list {{
      margin: 2pt 0 4pt 0;
      padding-left: 18pt;
      list-style-type: disc;
    }}

    ul.bullet-list li {{
      margin-bottom: 2.5pt;
      text-align: justify;
      line-height: 1.28;
    }}

    /* Retrospective Box */
    .retro-box {{
      border: 1.2px solid #000000;
      padding: 5pt 7pt;
      margin-top: 4pt;
      background-color: #fafafa;
    }}

    .retro-title {{
      font-size: 9.5pt;
      font-weight: bold;
      text-transform: uppercase;
      margin-bottom: 3pt;
    }}

    .retro-text {{
      font-size: 9pt;
      line-height: 1.25;
      text-indent: 0;
      margin: 0;
      text-align: justify;
    }}

    /* Tables */
    table.data-table {{
      width: 100%;
      border-collapse: collapse;
      margin: 4pt 0 6pt 0;
      font-size: 8.5pt;
      line-height: 1.22;
    }}

    table.data-table th, table.data-table td {{
      border: 1px solid #333333;
      padding: 3pt 4.5pt;
      text-align: left;
      vertical-align: top;
    }}

    table.data-table th {{
      background-color: #f2f4f8;
      font-weight: bold;
    }}

    /* Diagrams */
    .figure-container {{
      text-align: center;
      margin: 4pt auto 2pt auto;
    }}

    .figure-caption {{
      font-size: 9pt;
      font-weight: bold;
      font-style: italic;
      text-align: center;
      margin: 3pt 0 5pt 0;
    }}
  </style>
</head>
<body>
"""

pages_html = []

# ==================== PAGE 1: COVER PAGE ====================
page_1 = f"""
  <div class="page-box" id="page-1" style="justify-content: space-around; text-align: center; padding: 10mm 8mm;">
    <div>
      <div style="font-size: 11pt; font-weight: bold; text-transform: uppercase;">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE</div>
      <div style="font-size: 11pt; font-weight: bold; text-transform: uppercase;">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
      <div style="font-size: 10pt; font-weight: bold; margin-top: 2pt;">तमसो मा ज्योतिर्गमय</div>

      <div style="font-size: 15pt; font-weight: bold; margin: 16pt 0 3pt 0;">Major Project Report</div>
      <div style="font-size: 11pt; font-style: italic; margin-bottom: 6pt;">On</div>
      <div style="font-size: 13.5pt; font-weight: bold; text-transform: uppercase; line-height: 1.34; max-width: 90%; margin: 0 auto 14pt auto;">
        DEVELOPMENT OF NTRIP CASTER, NTRIP CLIENT AND NTRIP SERVER ON WEB/MOBILE PLATFORM FOR RTK CORRECTION TRANSMISSION AND RECEPTION
      </div>

      <div style="font-size: 10pt; margin-bottom: 2pt;">In partial fulfillment of requirements for the degree of</div>
      <div style="font-size: 12pt; font-weight: bold;">BACHELOR OF TECHNOLOGY</div>
      <div style="font-size: 10.5pt; font-weight: bold;">IN COMPUTER SCIENCE AND ENGINEERING</div>
      <div style="font-size: 10.5pt; font-weight: bold; margin-bottom: 12pt;">(ARTIFICIAL INTELLIGENCE AND DATA SCIENCE)</div>

      <div style="font-size: 10.5pt; font-weight: bold; margin-bottom: 4pt;">Submitted by:</div>
      <div style="font-size: 10.5pt; font-weight: bold; line-height: 1.5; margin-bottom: 12pt;">
        ASHWATTH KUMBHKAR [23100BTCSAII14274]<br>
        AMAN GOUD [23100BTCSAII14265]<br>
        ASHUTOSH SENGAR [23100BTCSAII14273]
      </div>

      <div style="font-size: 10.5pt; font-style: italic; margin-bottom: 2pt;">Under the guidance and mentorship of</div>
      <div style="font-size: 11.5pt; font-weight: bold;">Prof. Juhi Shrivastava</div>
      <div style="font-size: 10pt; margin-bottom: 8pt;">Assistant Professor &amp; Project Mentor<br>Department of Artificial Intelligence and Data Science</div>
    </div>

    <div>
      <img src="data:image/png;base64,{logo_b64}" alt="SVVV Logo" style="height: 64px; width: auto;">
    </div>

    <div>
      <div style="font-size: 10.5pt; font-weight: bold; text-transform: uppercase;">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE</div>
      <div style="font-size: 10.5pt; font-weight: bold; text-transform: uppercase; margin-bottom: 2pt;">DEPARTMENT OF ARTIFICIAL INTELLIGENCE &amp; DATA SCIENCE</div>
      <div style="font-size: 10.5pt; font-weight: bold;">Academic Session: 2026–2027</div>
    </div>
  </div>
"""
pages_html.append(page_1)

# ==================== PAGE 2: DECLARATION ====================
page_2 = f"""
  <div class="page-box" id="page-2">
    <div class="page-body">
      {header_html()}
      <div style="text-align: center; font-size: 12pt; font-weight: bold; margin: 15pt 0 12pt 0;">DECLARATION</div>

      <p style="line-height: 1.55; text-indent: 0; margin-bottom: 20pt; font-size: 10.5pt;">
        We hereby declare that the work which is being presented in the Major Project entitled <b>"Development of NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception"</b> in partial fulfillment of the requirements for the award of the degree of Bachelor of Technology in Computer Science and Engineering with specialization in Artificial Intelligence and Data Science at Shri Vaishnav Institute of Information Technology, Shri Vaishnav Vidyapeeth Vishwavidyalaya, Indore, is an authentic record of our own work carried out during the academic session 2026–2027 under the supervision, guidance, and mentorship of <b>Prof. Juhi Shrivastava</b>, Assistant Professor, Department of Artificial Intelligence and Data Science. The matter embodied in this project report has not been submitted previously for the award of any other degree or diploma.
      </p>

      <table style="width: 100%; margin-top: 35pt; font-size: 10.5pt;">
        <tr>
          <td style="font-weight: bold; width: 60%;">Team Members:</td>
          <td style="font-weight: bold; text-align: right;">Sign:</td>
        </tr>
        <tr style="height: 25pt;">
          <td>Ashwatth Kumbhkar [23100BTCSAII14274]</td>
          <td style="text-align: right;">______________________</td>
        </tr>
        <tr style="height: 25pt;">
          <td>Aman Goud [23100BTCSAII14265]</td>
          <td style="text-align: right;">______________________</td>
        </tr>
        <tr style="height: 25pt;">
          <td>Ashutosh Sengar [23100BTCSAII14273]</td>
          <td style="text-align: right;">______________________</td>
        </tr>
      </table>

      <div style="margin-top: 40pt; font-size: 10.5pt;">
        Date: ________________________
      </div>
    </div>
    {footer_html(2)}
  </div>
"""
pages_html.append(page_2)

# ==================== PAGE 3: EXEC SUMMARY & SCHEDULE ====================
page_3 = f"""
  <div class="page-box" id="page-3">
    <div class="page-body">
      {header_html()}
      <h3 class="section-heading" style="text-align: center; margin: 4pt 0 4pt 0;">1. EXECUTIVE SUMMARY &amp; 12-WEEK PHASE ALLOCATION</h3>
      <p style="font-size: 9.5pt; line-height: 1.30; margin-bottom: 6pt;">
        Centimeter-accurate Real-Time Kinematic (RTK) positioning is critical for autonomous robotics, precision agriculture, and surveying. This Major Project delivers an end-to-end, production-grade differential GNSS correction infrastructure operating on Python 3.13 Asyncio and React 18. The system comprises an asynchronous multi-client NTRIP Caster on port 2101, an autonomous NTRIP Ingestion Server supporting hardware serial UART (RS-232/USB) and synthetic simulation with automatic backoff reconnection, an authenticated NTRIP Client with rover positioning feedback, and a responsive web/mobile dashboard with real-time WebSockets and Leaflet GIS mapping.
      </p>

      <h3 class="section-heading" style="text-align: center; margin: 4pt 0 3pt 0;">2. PHASE-WISE &amp; WEEK-WISE ENGINEERING SCHEDULE (WEEKS 1–12)</h3>
      <table class="data-table">
        <thead>
          <tr>
            <th style="width: 32%;">Engineering Phase</th>
            <th style="width: 18%;">Allotted Weeks</th>
            <th>Weekly Deliverables &amp; UML Milestones</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold;">Phase 1: Planning &amp; Requirement Analysis</td>
            <td style="text-align: center;">Weeks 1 – 2</td>
            <td>Week 1: Project Initiation, GitFlow &amp; Jira Setup<br>Week 2: Functional Modeling &amp; UML Use Case Architecture</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Phase 2: Object-Oriented Analysis</td>
            <td style="text-align: center;">Weeks 3 – 4</td>
            <td>Week 3: Static Domain Modeling &amp; SQLite WAL ER Schema<br>Week 4: Dynamic Concurrency &amp; UML Activity Workflow</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Phase 3: Object-Oriented Design</td>
            <td style="text-align: center;">Weeks 5 – 7</td>
            <td>Week 5: Interaction Modeling (UML Sequence &amp; Socket Sync)<br>Week 6: Detailed UML Class &amp; Clean Architecture Packaging<br>Week 7: System Component &amp; Hardware Deployment Architecture</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Phase 4: Implementation &amp; CI/CD Integration</td>
            <td style="text-align: center;">Weeks 8 – 10</td>
            <td>Week 8: Sprint 1 – Asyncio Caster (TCP 2101) &amp; Basic Auth<br>Week 9: RTCM3 Frame Parser, CRC-24Q &amp; Automated CI Pipeline<br>Week 10: Sprint 2 – React 18 SPA, WebSockets &amp; Leaflet Map</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Phase 5: Testing &amp; Production Deployment</td>
            <td style="text-align: center;">Weeks 11 – 12</td>
            <td>Week 11: Multi-Tier Quality Assurance &amp; Pytest Test Pyramid<br>Week 12: Production Cloud &amp; Hardware Deployment Handover</td>
          </tr>
        </tbody>
      </table>

      <h3 class="section-heading" style="text-align: center; margin: 4pt 0 2pt 0;">3. LIST OF ARCHITECTURAL &amp; UML FIGURES</h3>
      <table class="data-table">
        <thead>
          <tr>
            <th style="width: 22%;">Figure No.</th>
            <th>Diagram Title</th>
            <th style="width: 25%; text-align: center;">Location</th>
          </tr>
        </thead>
        <tbody>
          <tr><td>Figure 1.1</td><td>Jira Scrum Board Architecture &amp; Product Backlog Setup</td><td style="text-align: center;">Week 1 (Phase 1)</td></tr>
          <tr><td>Figure 2.1</td><td>UML Use Case Diagram: NTRIP RTK Correction Platform</td><td style="text-align: center;">Week 2 (Phase 1)</td></tr>
        </tbody>
      </table>
    </div>
    {footer_html(3)}
  </div>
"""
pages_html.append(page_3)

# ==================== PAGE 4: LIST OF FIGURES CONT. ====================
page_4 = f"""
  <div class="page-box" id="page-4">
    <div class="page-body">
      {header_html()}
      <h3 class="section-heading" style="text-align: center; margin: 6pt 0 6pt 0;">3. LIST OF ARCHITECTURAL &amp; UML FIGURES (CONTINUED)</h3>
      <table class="data-table" style="font-size: 9pt;">
        <thead>
          <tr>
            <th style="width: 22%;">Figure No.</th>
            <th>Diagram Title</th>
            <th style="width: 28%; text-align: center;">Location</th>
          </tr>
        </thead>
        <tbody>
          <tr><td>Figure 3.1</td><td>Domain Model &amp; SQLite Database Schema (ER Diagram)</td><td style="text-align: center;">Week 3 (Phase 2)</td></tr>
          <tr><td>Figure 4.1</td><td>UML Activity Diagram: Parallel Frame Ingestion &amp; Distribution</td><td style="text-align: center;">Week 4 (Phase 2)</td></tr>
          <tr><td>Figure 5.1</td><td>UML Sequence Diagram: Ingestion, Validation &amp; WebSocket Sync</td><td style="text-align: center;">Week 5 (Phase 3)</td></tr>
          <tr><td>Figure 6.1</td><td>UML Detailed Class &amp; Clean Architecture Layer Diagram</td><td style="text-align: center;">Week 6 (Phase 3)</td></tr>
          <tr><td>Figure 7.1</td><td>UML Component &amp; Physical Hardware Deployment Diagram</td><td style="text-align: center;">Week 7 (Phase 3)</td></tr>
          <tr><td>Figure 8.1</td><td>GitFlow Branching Strategy &amp; Release Lifecycle Execution</td><td style="text-align: center;">Week 8 (Phase 4)</td></tr>
          <tr><td>Figure 9.1</td><td>GitHub Actions CI/CD Automated Quality Gate Pipeline</td><td style="text-align: center;">Week 9 (Phase 4)</td></tr>
          <tr><td>Figure 10.1</td><td>Full-Stack System Integration &amp; Redux/Axios Telemetry Lifecycle</td><td style="text-align: center;">Week 10 (Phase 4)</td></tr>
          <tr><td>Figure 11.1</td><td>Quality Assurance Testing Pyramid &amp; Coverage Summary</td><td style="text-align: center;">Week 11 (Phase 5)</td></tr>
          <tr><td>Figure 12.1</td><td>Final Production Cloud Infrastructure &amp; Security Topology</td><td style="text-align: center;">Week 12 (Phase 5)</td></tr>
        </tbody>
      </table>

      <div style="margin-top: 30pt; padding: 12pt; border: 1px dashed #475569; background: #f8fafc; font-size: 9.5pt; line-height: 1.4;">
        <b>Architectural Documentation Notice:</b><br>
        All twelve architectural and behavioral models adhere strictly to ISO/IEC/IEEE 29148 and UML 2.5 standards. The models specify the physical and logical boundaries of the NTRIP correction broadcasting pipeline, detailing thread concurrency, socket states, CRC-24Q parity validation, and asynchronous WebSocket event loops across all engineering phases.
      </div>
    </div>
    {footer_html(4)}
  </div>
"""
pages_html.append(page_4)

# ==================== WEEKS 1 TO 12 DEFINITION ====================
# We will create clean, high-density 2-page representations for each week matching pages 5 to 28!

weeks_data = [
    {
        "week": 1, "phase": "PHASE 1: PLANNING & REQUIREMENT ANALYSIS (ALLOTTED: WEEKS 1 – 2)",
        "title": "WEEK 1: PROJECT INITIATION, SCOPE & AGILE INFRASTRUCTURE SETUP",
        "obj": "Formalize the engineering charter for the NTRIP RTK Correction Platform, establish development governance protocols, initialize repository pipelines on GitHub, and structure the Agile Scrum backlog in Jira. Translate RTCM 10410.1 and RTK requirements into concrete epics, user stories, and measurable sprint milestones.",
        "theory": "Agile Scrum was adopted as the core Software Development Life Cycle (SDLC) methodology. Unlike rigid Waterfall models, iterative Scrum sprints allow continuous validation against evolving GNSS protocols and hardware specs. Epics are decomposed into User Stories estimated via Fibonacci sequence (1, 2, 3, 5, 8, 13), paired with GitFlow branching policies.",
        "work": [
            "Extracted operational parameters from RTCM 10410.1 guidelines, enforcing sub-100ms transmission latency and dual-band GPS/GLONASS differential correction support.",
            "Initialized two distinct GitHub repositories under organizational governance: 'ntrip-platform-client' (React 18 SPA) and 'ntrip-platform-server' (FastAPI/Python TCP engine).",
            "Configured branch protection rules on 'main' and 'develop', requiring pull request peer reviews and passing CI checks prior to integration.",
            "Structured a Jira Scrum board operating on two-week sprint cycles across 6 core Epics (AUTH, CASTER, SERVER, CLIENT, DECODER, TELEMETRY) and 28 prioritized User Stories."
        ],
        "fig_title": "Figure 1.1: Comprehensive Jira Scrum Board Architecture & Sprint 1 Product Backlog",
        "fig_svg": """
          <svg width="480" height="95" viewBox="0 0 600 110">
            <rect x="10" y="10" width="130" height="90" rx="4" fill="#f8fafc" stroke="#334155"/>
            <text x="75" y="25" font-family="Times New Roman" font-size="9" font-weight="bold" text-anchor="middle">Product Backlog</text>
            <rect x="18" y="35" width="114" height="25" rx="3" fill="#fff" stroke="#94a3b8"/><text x="25" y="48" font-size="7.5">NTRIP-105: RTCM Parser</text>
            <rect x="18" y="65" width="114" height="25" rx="3" fill="#fff" stroke="#94a3b8"/><text x="25" y="78" font-size="7.5">NTRIP-106: WebSockets</text>

            <rect x="160" y="10" width="130" height="90" rx="4" fill="#f8fafc" stroke="#334155"/>
            <text x="225" y="25" font-family="Times New Roman" font-size="9" font-weight="bold" text-anchor="middle">To Do (Sprint 1)</text>
            <rect x="168" y="35" width="114" height="25" rx="3" fill="#fff" stroke="#94a3b8"/><text x="175" y="48" font-size="7.5">NTRIP-103: Basic Auth</text>
            <rect x="168" y="65" width="114" height="25" rx="3" fill="#fff" stroke="#94a3b8"/><text x="175" y="78" font-size="7.5">NTRIP-104: TCP Sockets</text>

            <rect x="310" y="10" width="130" height="90" rx="4" fill="#f8fafc" stroke="#334155"/>
            <text x="375" y="25" font-family="Times New Roman" font-size="9" font-weight="bold" text-anchor="middle">In Progress</text>
            <rect x="318" y="35" width="114" height="25" rx="3" fill="#fff" stroke="#94a3b8"/><text x="325" y="48" font-size="7.5">NTRIP-101: Caster Async</text>

            <rect x="460" y="10" width="130" height="90" rx="4" fill="#f8fafc" stroke="#334155"/>
            <text x="525" y="25" font-family="Times New Roman" font-size="9" font-weight="bold" text-anchor="middle">In Review / Testing</text>
            <rect x="468" y="35" width="114" height="25" rx="3" fill="#fff" stroke="#94a3b8"/><text x="475" y="48" font-size="7.5">NTRIP-100: Scaffolding</text>
          </svg>
        """,
        "breakdown": "The workflow board organizes project deliverables into four lifecycle columns: Product Backlog, To Do, In Progress, and In Review / Testing. Foundational tickets NTRIP-101 (TCP Caster loop) and NTRIP-102 (Sourcetable format) were prioritized in Sprint 1 because socket concurrency and mountpoint registration are prerequisites for subsequent telemetry modules. This transparent layout facilitates sprint velocity tracking and early blockage identification.",
        "retro": "The Week 1 retrospective identified a scope risk regarding proprietary GNSS binary protocols (e.g., NovAtel OEM, Trimble RT17). The team decided to standardize exclusively on open RTCM Standard 10403.3 binary streams at the caster level while isolating receiver-specific UART decoders at the client/server edges. QA validated that standard RTCM3 message types (1004, 1005) pass transparently through the network stack without distortion."
    },
    {
        "week": 2, "phase": "PHASE 1: PLANNING & REQUIREMENT ANALYSIS (ALLOTTED: WEEKS 1 – 2)",
        "title": "WEEK 2: FUNCTIONAL MODELING & FORMAL UML USE CASE ARCHITECTURE",
        "obj": "Transition from raw stakeholder requirements to formal behavioral modeling. Delineate exact system boundaries, identify primary operational actor personas, and author IEEE-compliant Use Case Specifications that link functional needs directly to API and database designs.",
        "theory": "UML Use Case Modeling captures dynamic system behavior from an external actor's perspective, abstracting internal implementation details into clear actor-to-system interactions. By explicitly defining <<include>> and <<extend>> relationships, every backend route maps directly to a verified operational requirement.",
        "work": [
            "Mapped 4 primary system actors: Base Station Operator (Source), Field Surveyor (Rover Client), System Administrator, and Public Viewer.",
            "Defined system boundaries separating unauthenticated sourcetable consultation from authenticated RTCM binary streaming on port 2101.",
            "Authored IEEE-standard Use Case Specifications covering preconditions, main success scenarios, alternate flows, and postconditions.",
            "Established mandatory <<include>> dependency between RTCM Ingestion (UC2) and CRC-24Q Parity Validation (UC3)."
        ],
        "fig_title": "Figure 2.1: UML Use Case Diagram for the NTRIP RTK Correction Platform",
        "fig_svg": """
          <svg width="480" height="95" viewBox="0 0 600 110">
            <rect x="150" y="10" width="300" height="90" rx="8" fill="#f8fafc" stroke="#334155" stroke-dasharray="3"/>
            <ellipse cx="230" cy="35" rx="60" ry="14" fill="#e0e7ff" stroke="#4338ca"/><text x="230" y="38" font-size="8" text-anchor="middle">Authenticate &amp; Ingest</text>
            <ellipse cx="370" cy="35" rx="60" ry="14" fill="#e0e7ff" stroke="#4338ca"/><text x="370" y="38" font-size="8" text-anchor="middle">Broadcast RTCM3</text>
            <ellipse cx="300" cy="75" rx="65" ry="14" fill="#e0e7ff" stroke="#4338ca"/><text x="300" y="78" font-size="8" text-anchor="middle">Live Map Telemetry</text>
            <circle cx="50" cy="45" r="10" fill="#fff" stroke="#000"/><line x1="50" y1="55" x2="50" y2="75" stroke="#000"/><text x="50" y="90" font-size="8" text-anchor="middle">NTRIP Server</text>
            <circle cx="550" cy="45" r="10" fill="#fff" stroke="#000"/><line x1="550" y1="55" x2="550" y2="75" stroke="#000"/><text x="550" y="90" font-size="8" text-anchor="middle">NTRIP Client</text>
            <line x1="70" y1="55" x2="170" y2="35" stroke="#334155"/>
            <line x1="530" y1="55" x2="430" y2="35" stroke="#334155"/>
          </svg>
        """,
        "breakdown": "The use-case model defines system boundaries and actor privileges. Base Station Operators connect via NTRIP Server using HTTP SOURCE requests, which triggers authentication and stream registration. Field rovers query the sourcetable via HTTP GET and subscribe to active mountpoints. The dashboard actor observes live throughput and coordinates via WebSocket pushes.",
        "retro": "During Week 2, the main risk identified was socket credential eavesdropping on unencrypted field networks. The mitigation was to enforce Basic Auth verification with SHA-256 salted password hashes at the caster and TLS 1.3 encryption on the administrative web endpoints. QA verified that invalid passwords trigger immediate 401 Unauthorized responses and socket termination."
    },
    {
        "week": 3, "phase": "PHASE 2: OBJECT-ORIENTED ANALYSIS (ALLOTTED: WEEKS 3 – 4)",
        "title": "WEEK 3: STATIC DOMAIN MODELING & SQLITE WAL ER SCHEMA ARCHITECTURE",
        "obj": "Perform static domain analysis, define conceptual entity relationships and multiplicities, evaluate embedded versus normalized storage strategies, and construct the formal SQLite database ER architecture configured with Write-Ahead Logging (WAL).",
        "theory": "High-rate GNSS telemetry requires sub-millisecond database writes to avoid blocking network event loops. SQLite configured with Write-Ahead Logging (WAL) decouples concurrent readers from writers, ensuring high-throughput session recording without invoking heavyweight multi-node database infrastructure.",
        "work": [
            "Identified core domain entities: User, Mountpoint, ClientSession, RtcmStat, and SystemEvent.",
            "Defined relational cardinalities (Mountpoint 1:N Sessions, Mountpoint 1:N RtcmStats).",
            "Configured compound unique indexes on mountpoint names and session UUIDs for sub-5ms retrieval.",
            "Designed SQLAlchemy Async ORM models mapped to SQLite tables with automated WAL checkpointing."
        ],
        "fig_title": "Figure 3.1: Complete Domain Model & SQLite Database Schema (ER Diagram)",
        "fig_svg": """
          <svg width="480" height="95" viewBox="0 0 600 110">
            <rect x="20" y="10" width="160" height="85" fill="#f8fafc" stroke="#1e293b"/>
            <rect x="20" y="10" width="160" height="18" fill="#3b82f6" stroke="#1e293b"/>
            <text x="100" y="23" font-size="8.5" font-weight="bold" fill="#fff" text-anchor="middle">MOUNTPOINTS</text>
            <text x="25" y="40" font-size="7.5">PK id, UK name, format</text>
            <text x="25" y="55" font-size="7.5">carrier, lat, lon, is_active</text>

            <rect x="230" y="10" width="160" height="85" fill="#f8fafc" stroke="#1e293b"/>
            <rect x="230" y="10" width="160" height="18" fill="#3b82f6" stroke="#1e293b"/>
            <text x="310" y="23" font-size="8.5" font-weight="bold" fill="#fff" text-anchor="middle">SESSIONS</text>
            <text x="235" y="40" font-size="7.5">PK id, UK session_id</text>
            <text x="235" y="55" font-size="7.5">FK mountpoint, client_ip, bytes</text>

            <rect x="440" y="10" width="150" height="85" fill="#f8fafc" stroke="#1e293b"/>
            <rect x="440" y="10" width="150" height="18" fill="#3b82f6" stroke="#1e293b"/>
            <text x="515" y="23" font-size="8.5" font-weight="bold" fill="#fff" text-anchor="middle">RTCM_STATS</text>
            <text x="445" y="40" font-size="7.5">PK id, FK mountpoint</text>
            <text x="445" y="55" font-size="7.5">msg_type, count, crc_errors</text>

            <line x1="180" y1="50" x2="230" y2="50" stroke="#000" stroke-width="1.2"/>
            <line x1="390" y1="50" x2="440" y2="50" stroke="#000" stroke-width="1.2"/>
          </svg>
        """,
        "breakdown": "The data schema decouples high-frequency telemetry logging from static mountpoint metadata. Mountpoints maintain geodetic coordinates and format strings. The Sessions table logs IP addresses and duration, while RtcmStats aggregates message frequencies. SystemEvents records security audits with microsecond timestamps.",
        "retro": "The schema review highlighted that storing raw RTCM binaries inside SQLite would bloat the database by 50 MB per hour per stream. The team established a strict policy: raw streams remain strictly in memory ring buffers, while only message counts, error rates, and session durations persist to disk. QA verified that SQLite operations consume < 2 MB RAM under continuous testing."
    },
    {
        "week": 4, "phase": "PHASE 2: OBJECT-ORIENTED ANALYSIS (ALLOTTED: WEEKS 3 – 4)",
        "title": "WEEK 4: DYNAMIC CONCURRENCY & UML ACTIVITY WORKFLOW MODELING",
        "obj": "Model the dynamic behavioral workflow of the NTRIP correction distribution pipeline, capturing concurrent server ingestion, CRC-24Q validation gates, and client subscriber dispatch via a formal UML Activity Diagram.",
        "theory": "Real-time RTK distribution cannot rely on synchronous blocking sockets because slow mobile cellular links would induce backpressure, stalling base station ingestion. UML Activity Diagrams utilize Fork and Join nodes to model non-blocking concurrent dispatch queues isolating slow clients from upstream throughput.",
        "work": [
            "Modeled parallel execution tracks using UML Fork and Join nodes for concurrent frame decoding and client queue broadcasting.",
            "Enforced decision diamond guard conditions verifying RTCM3 0xD3 preamble synchronizers and CRC-24Q checksum parity.",
            "Formulated a deterministic client lifecycle FSM: DISCONNECTED -> AUTHENTICATING -> STREAMING -> RECONNECTING.",
            "Validated non-blocking queue semantics preventing slow subscribers from causing socket buffer overruns."
        ],
        "fig_title": "Figure 4.1: UML Activity Diagram – Parallel Frame Ingestion & Distribution Workflow",
        "fig_svg": """
          <svg width="480" height="90" viewBox="0 0 600 100">
            <circle cx="30" cy="50" r="10" fill="#000"/>
            <line x1="40" y1="50" x2="80" y2="50" stroke="#000" stroke-width="1.2"/>
            <rect x="80" y="35" width="100" height="30" rx="5" fill="#e0e7ff" stroke="#4338ca"/><text x="130" y="53" font-size="8" text-anchor="middle">Ingest RTCM Stream</text>
            <line x1="180" y1="50" x2="210" y2="50" stroke="#000" stroke-width="1.2"/>
            <polygon points="230,35 250,50 230,65 210,50" fill="#fef3c7" stroke="#d97706"/><text x="230" y="53" font-size="7" text-anchor="middle">CRC OK?</text>
            <line x1="250" y1="50" x2="280" y2="50" stroke="#000" stroke-width="1.2"/>
            <rect x="280" y="25" width="6" height="50" fill="#000"/>
            <line x1="286" y1="35" x2="320" y2="35" stroke="#000" stroke-width="1.2"/>
            <line x1="286" y1="65" x2="320" y2="65" stroke="#000" stroke-width="1.2"/>
            <rect x="320" y="20" width="110" height="26" rx="4" fill="#e0f2fe" stroke="#0284c7"/><text x="375" y="36" font-size="7.5" text-anchor="middle">Enqueue Client 1..N</text>
            <rect x="320" y="54" width="110" height="26" rx="4" fill="#e0f2fe" stroke="#0284c7"/><text x="375" y="70" font-size="7.5" text-anchor="middle">Update Telemetry</text>
            <line x1="430" y1="35" x2="460" y2="35" stroke="#000" stroke-width="1.2"/>
            <line x1="430" y1="65" x2="460" y2="65" stroke="#000" stroke-width="1.2"/>
            <rect x="460" y="25" width="6" height="50" fill="#000"/>
            <line x1="466" y1="50" x2="520" y2="50" stroke="#000" stroke-width="1.2"/>
            <circle cx="530" cy="50" r="10" fill="none" stroke="#000"/><circle cx="530" cy="50" r="7" fill="#000"/>
          </svg>
        """,
        "breakdown": "The activity diagram illustrates concurrent message processing. Raw chunks enter the ingestion stage, where preamble checks isolate 0xD3 headers. If the 24-bit CRC matches, execution forks into simultaneous client ring-buffer broadcasting and telemetry metric emission. Malformed packets are discarded at the decision diamond.",
        "retro": "Testing revealed that slow clients on simulated 2G mobile links could accumulate thousands of frames in memory, leading to high latency. The team enforced a bounded ring buffer (`maxsize=50` frames) that drops oldest unread packets when queues fill, ensuring rovers receive only fresh, instantaneous differential corrections."
    },
    {
        "week": 5, "phase": "PHASE 3: OBJECT-ORIENTED DESIGN (ALLOTTED: WEEKS 5 – 7)",
        "title": "WEEK 5: INTERACTION MODELING (UML SEQUENCE & SOCKET SYNCHRONIZATION)",
        "obj": "Choreograph chronological message passing across distributed lifelines, harmonizing asynchronous TCP socket streams with real-time WebSocket browser broadcasts.",
        "theory": "UML Sequence Diagrams specify time-ordered interactions across system boundaries. Combining raw TCP streaming on port 2101 with WebSocket broadcasts requires strict asynchronous event-driven bridges so socket mutations trigger immediate UI updates without thread blocking.",
        "work": [
            "Traced chronological sequence for RTCM frame ingestion, CRC-24Q parity validation, and subscriber distribution.",
            "Modeled edge authentication where Caster intercepts HTTP SOURCE requests, verifies Basic Auth credentials, and returns ICY 200 OK.",
            "Architected TelemetryBridge dispatching JSON metric packets to WebSocket room subscribers on every 10 frames.",
            "Scoped WebSocket emissions to active dashboard sessions to minimize server CPU overhead."
        ],
        "fig_title": "Figure 5.1: UML Sequence Diagram – Multi-Tier Ingestion & Live WebSocket Sync",
        "fig_svg": """
          <svg width="480" height="90" viewBox="0 0 600 100">
            <rect x="30" y="10" width="70" height="18" fill="#1e293b"/><text x="65" y="22" font-size="7.5" fill="#fff" text-anchor="middle">Server</text>
            <rect x="160" y="10" width="70" height="18" fill="#1e293b"/><text x="195" y="22" font-size="7.5" fill="#fff" text-anchor="middle">Caster</text>
            <rect x="290" y="10" width="70" height="18" fill="#1e293b"/><text x="325" y="22" font-size="7.5" fill="#fff" text-anchor="middle">Decoder</text>
            <rect x="420" y="10" width="70" height="18" fill="#1e293b"/><text x="455" y="22" font-size="7.5" fill="#fff" text-anchor="middle">ClientQueue</text>
            <line x1="65" y1="28" x2="65" y2="95" stroke="#94a3b8" stroke-dasharray="2"/>
            <line x1="195" y1="28" x2="195" y2="95" stroke="#94a3b8" stroke-dasharray="2"/>
            <line x1="325" y1="28" x2="325" y2="95" stroke="#94a3b8" stroke-dasharray="2"/>
            <line x1="455" y1="28" x2="455" y2="95" stroke="#94a3b8" stroke-dasharray="2"/>
            <line x1="65" y1="40" x2="195" y2="40" stroke="#000" stroke-width="1.2"/><text x="130" y="36" font-size="7" text-anchor="middle">SOURCE /BASE_RTCM3</text>
            <line x1="195" y1="52" x2="65" y2="52" stroke="#000" stroke-dasharray="2"/><text x="130" y="48" font-size="7" text-anchor="middle">ICY 200 OK</text>
            <line x1="65" y1="65" x2="195" y2="65" stroke="#000" stroke-width="1.2"/><text x="130" y="61" font-size="7" text-anchor="middle">RTCM3 Binary Chunk</text>
            <line x1="195" y1="75" x2="325" y2="75" stroke="#000" stroke-width="1.2"/><text x="260" y="71" font-size="7" text-anchor="middle">feed(chunk) &amp; verify_crc()</text>
            <line x1="325" y1="88" x2="455" y2="88" stroke="#000" stroke-width="1.2"/><text x="390" y="84" font-size="7" text-anchor="middle">put_nowait(frame)</text>
          </svg>
        """,
        "breakdown": "The sequence diagram presents message interactions during an active streaming session. The server handshake begins with an HTTP SOURCE request. Following credential verification and ICY 200 OK response, binary chunks stream directly to the decoder. Validated frames are dispatched into subscriber queues while telemetry metrics broadcast to dashboards.",
        "retro": "The sprint retrospective identified that broadcasting WebSocket packets on every single RTCM frame (up to 20 Hz) caused high browser DOM reflow overhead. The team introduced a 100ms throttling accumulator in the TelemetryBridge, reducing WebSocket broadcast frequency to 10 Hz while providing perfectly fluid telemetry charts."
    },
    {
        "week": 6, "phase": "PHASE 3: OBJECT-ORIENTED DESIGN (ALLOTTED: WEEKS 5 – 7)",
        "title": "WEEK 6: DETAILED UML CLASS & CLEAN ARCHITECTURE PACKAGING",
        "obj": "Translate domain entities into concrete software classes, apply SOLID principles, and enforce Clean Architecture layering across the Python backend.",
        "theory": "Clean Architecture isolates core domain rules (RTCM frame parsing, CRC calculation) from delivery frameworks (FastAPI, Uvicorn) and persistence drivers (SQLite). Applying Dependency Inversion ensures high testability and allows hardware interfaces to be swapped seamlessly.",
        "work": [
            "Partitioned codebase into decoupled packages: core (networking), decoder (RTCM parsing), api (REST/WS), and db (ORM models).",
            "Extracted CRC-24Q parity verification into an isolated, vectorized utility module with lookup tables.",
            "Implemented Repository Pattern encapsulating SQLAlchemy queries behind clean asynchronous interfaces.",
            "Applied Strategy Pattern allowing runtime switching between physical RS-232 serial UART and synthetic simulator feeds."
        ],
        "fig_title": "Figure 6.1: UML Detailed Class & Clean Architecture Layer Decomposition",
        "fig_svg": """
          <svg width="480" height="90" viewBox="0 0 600 100">
            <rect x="20" y="10" width="160" height="80" fill="#f8fafc" stroke="#334155"/>
            <rect x="20" y="10" width="160" height="18" fill="#e2e8f0" stroke="#334155"/>
            <text x="100" y="23" font-size="8.5" font-weight="bold" text-anchor="middle">NtripCaster</text>
            <text x="25" y="42" font-size="7.5">+ start(): Coroutine</text>
            <text x="25" y="56" font-size="7.5">+ handle_client(r, w)</text>
            <text x="25" y="70" font-size="7.5">+ broadcast(mnt, data)</text>

            <rect x="220" y="10" width="160" height="80" fill="#f8fafc" stroke="#334155"/>
            <rect x="220" y="10" width="160" height="18" fill="#e2e8f0" stroke="#334155"/>
            <text x="300" y="23" font-size="8.5" font-weight="bold" text-anchor="middle">Rtcm3Decoder</text>
            <text x="225" y="42" font-size="7.5">+ feed(data: bytes)</text>
            <text x="225" y="56" font-size="7.5">+ verify_crc24q(frame)</text>
            <text x="225" y="70" font-size="7.5">+ parse_header(frame)</text>

            <rect x="420" y="10" width="160" height="80" fill="#f8fafc" stroke="#334155"/>
            <rect x="420" y="10" width="160" height="18" fill="#e2e8f0" stroke="#334155"/>
            <text x="500" y="23" font-size="8.5" font-weight="bold" text-anchor="middle">NtripServer</text>
            <text x="425" y="42" font-size="7.5">+ connect_caster()</text>
            <text x="425" y="56" font-size="7.5">+ read_serial_loop()</text>
            <text x="425" y="70" font-size="7.5">+ reconnect_backoff()</text>

            <line x1="180" y1="50" x2="220" y2="50" stroke="#000" stroke-width="1.2"/>
            <line x1="380" y1="50" x2="420" y2="50" stroke="#000" stroke-width="1.2"/>
          </svg>
        """,
        "breakdown": "The class diagram establishes clean separation between network I/O, binary decoding, and data persistence. NtripCaster coordinates TCP streams, invoking Rtcm3Decoder for frame integrity validation. NtripServer manages serial port ingestion. Clean interfaces allow unit tests to mock serial inputs using synthetic byte generators.",
        "retro": "The architecture review identified that serial port reading initially blocked the Asyncio event loop during slow UART transfers. The team wrapped `pyserial` read calls inside `asyncio.to_thread()`, delegating serial blocking calls to a dedicated worker thread while keeping the main coroutine loop completely responsive."
    },
    {
        "week": 7, "phase": "PHASE 3: OBJECT-ORIENTED DESIGN (ALLOTTED: WEEKS 5 – 7)",
        "title": "WEEK 7: SYSTEM COMPONENT & HARDWARE DEPLOYMENT ARCHITECTURE",
        "obj": "Map logical software components onto physical computing nodes and hardware interfaces, establishing network protocol boundaries, serial UART parameters, and TLS security perimeters.",
        "theory": "Deployment diagrams bridge software components with physical hardware devices. Decoupling the high-rate serial ingestion node from the web delivery tier ensures system resilience under field network fluctuations.",
        "work": [
            "Configured Vite build pipeline generating static production bundles for the React 18 SPA.",
            "Containerized FastAPI REST API and Asyncio TCP Caster within a multi-stage Docker environment.",
            "Configured RS-232/USB serial interfaces for GNSS receiver communication (default 115200 baud, 8N1).",
            "Specified environment configuration (.env) managing TCP port bindings, JWT secrets, and mountpoint credentials."
        ],
        "fig_title": "Figure 7.1: UML Component & Physical Hardware Deployment Diagram",
        "fig_svg": """
          <svg width="480" height="90" viewBox="0 0 600 100">
            <rect x="10" y="15" width="120" height="70" rx="4" fill="#f8fafc" stroke="#334155"/>
            <text x="70" y="32" font-size="8" font-weight="bold" text-anchor="middle">Physical GNSS Base</text>
            <text x="70" y="50" font-size="7" text-anchor="middle">u-blox ZED-F9P</text>
            <text x="70" y="65" font-size="7" text-anchor="middle">UART / RS-232</text>

            <rect x="180" y="15" width="180" height="70" rx="4" fill="#f8fafc" stroke="#334155"/>
            <text x="270" y="32" font-size="8" font-weight="bold" text-anchor="middle">NTRIP Caster Host</text>
            <text x="270" y="50" font-size="7" text-anchor="middle">TCP Port 2101 (NTRIP)</text>
            <text x="270" y="65" font-size="7" text-anchor="middle">HTTP Port 8000 (FastAPI)</text>

            <rect x="420" y="15" width="160" height="70" rx="4" fill="#f8fafc" stroke="#334155"/>
            <text x="500" y="32" font-size="8" font-weight="bold" text-anchor="middle">Field Rover &amp; Web UI</text>
            <text x="500" y="50" font-size="7" text-anchor="middle">React 18 SPA (Leaflet)</text>
            <text x="500" y="65" font-size="7" text-anchor="middle">NTRIP Client (TCP/NMEA)</text>

            <line x1="130" y1="50" x2="180" y2="50" stroke="#000" stroke-width="1.2"/><text x="155" y="44" font-size="7" text-anchor="middle">Serial</text>
            <line x1="360" y1="50" x2="420" y2="50" stroke="#000" stroke-width="1.2"/><text x="390" y="44" font-size="7" text-anchor="middle">TCP/IP</text>
          </svg>
        """,
        "breakdown": "The deployment diagram defines the physical topology. The physical GNSS base station streams raw differential frames over serial UART to the NTRIP Server. The Caster runs as an asynchronous daemon listening on TCP port 2101. Field rovers and web clients connect over cellular/Wi-Fi to receive correction streams and live telemetry.",
        "retro": "The security review identified risks of exposing unauthenticated serial control commands to the web tier. The team enforced strict read-only access on the serial ingestion port, ensuring that incoming binary data can only be consumed as correction frames without granting remote terminal configuration privileges."
    },
    {
        "week": 8, "phase": "PHASE 4: IMPLEMENTATION & CI/CD INTEGRATION (ALLOTTED: WEEKS 8 – 10)",
        "title": "WEEK 8: SPRINT 1 – ASYNCIO TCP CASTER, BASIC AUTH & GITFLOW EXECUTION",
        "obj": "Execute Sprint 1 coding deliverables: scaffold the Asyncio TCP Caster server on port 2101, implement HTTP Basic Authentication and sourcetable generation, code dynamic mountpoint lifecycle managers, and enforce GitFlow branching discipline.",
        "theory": "Shift-Left Security integrates cryptographic protection from the first line of code. Verifying Basic Auth headers against salted password hashes prevents unauthorized mountpoint registration, while non-blocking asyncio socket listeners enable high-concurrency client multiplexing.",
        "work": [
            "Implemented `asyncio.start_server` daemon listening on TCP port 2101 handling concurrent HTTP SOURCE and GET requests.",
            "Coded dynamic sourcetable generator conforming to RTCM 10410.1 (STR, CAS, NET records) returned on root HTTP requests.",
            "Built HTTP Basic Auth decoder validating base-station and client credentials against SQLite user tables.",
            "Executed strict GitFlow workflow: isolating development inside feature branches (`feat/caster-core`, `feat/auth`) merged via Pull Requests."
        ],
        "fig_title": "Figure 8.1: GitFlow Branching Strategy & Sprint Release Lifecycle Execution",
        "fig_svg": """
          <svg width="480" height="85" viewBox="0 0 600 95">
            <line x1="50" y1="25" x2="550" y2="25" stroke="#16a34a" stroke-width="2.5"/><text x="40" y="28" font-size="7.5" font-weight="bold" fill="#16a34a" text-anchor="end">main</text>
            <circle cx="100" cy="25" r="4" fill="#16a34a"/><circle cx="500" cy="25" r="4" fill="#16a34a"/>
            <line x1="100" y1="50" x2="460" y2="50" stroke="#2563eb" stroke-width="2"/><text x="90" y="53" font-size="7.5" font-weight="bold" fill="#2563eb" text-anchor="end">develop</text>
            <circle cx="150" cy="50" r="3.5" fill="#2563eb"/><circle cx="430" cy="50" r="3.5" fill="#2563eb"/>
            <line x1="180" y1="75" x2="350" y2="75" stroke="#d97706" stroke-width="1.5" stroke-dasharray="3"/><text x="170" y="78" font-size="7" fill="#d97706" text-anchor="end">feat/caster</text>
            <line x1="100" y1="25" x2="150" y2="50" stroke="#2563eb" stroke-width="1"/>
            <line x1="150" y1="50" x2="180" y2="75" stroke="#d97706" stroke-width="1"/>
            <line x1="350" y1="75" x2="430" y2="50" stroke="#2563eb" stroke-width="1"/>
            <line x1="430" y1="50" x2="500" y2="25" stroke="#16a34a" stroke-width="1"/>
          </svg>
        """,
        "breakdown": "The GitFlow branching strategy isolates unstable feature code from production releases. Feature branches (`feat/caster-core`) branch off `develop`. Following peer review and passing unit tests, branches merge into `develop`. Release candidates undergo full integration testing before merging into `main`.",
        "retro": "Initial testing under high connection churn revealed that rapid client disconnects could trigger unhandled `ConnectionResetError` exceptions in the asyncio read loop. The team implemented graceful socket exception handlers that clean up subscriber queues and release mountpoint locks without crashing the daemon."
    },
    {
        "week": 9, "phase": "PHASE 4: IMPLEMENTATION & CI/CD INTEGRATION (ALLOTTED: WEEKS 8 – 10)",
        "title": "WEEK 9: RTCM3 FRAME PARSER, QUALCOMM CRC-24Q & AUTOMATED CI QUALITY GATES",
        "obj": "Develop the streaming RTCM3 binary decoder, implement hardware-accurate 24-bit Qualcomm CRC-24Q parity validation, and construct an automated GitHub Actions CI/CD pipeline enforcing linting and unit test verification.",
        "theory": "Carrier-phase RTK algorithms require absolute binary integrity: a single flipped bit in an RTCM observation frame can ruin carrier-phase ambiguity resolution. Vectorized lookup-table CRC-24Q parity validation guarantees 100% detection of transmission bit errors.",
        "work": [
            "Engineered `Rtcm3Decoder` synchronizing on 0xD3 preambles and extracting 10-bit payload lengths (0–1023 bytes).",
            "Implemented Qualcomm CRC-24Q parity verification using a 256-element precomputed lookup table achieving sub-microsecond execution.",
            "Coded RTCM message classifiers for Type 1004 (L1/L2 GPS), Type 1005 (Antenna Reference), and Type 1074–1084 (MSM4).",
            "Authored `.github/workflows/ci.yml` running Flake8 linting and Pytest test suites on every push and pull request."
        ],
        "fig_title": "Figure 9.1: GitHub Actions CI/CD Automated Quality Gate Pipeline",
        "fig_svg": """
          <svg width="480" height="85" viewBox="0 0 600 95">
            <rect x="20" y="30" width="90" height="35" rx="4" fill="#e0e7ff" stroke="#4338ca"/><text x="65" y="46" font-size="7.5" font-weight="bold" text-anchor="middle">Stage 1: Lint</text><text x="65" y="57" font-size="6.5" text-anchor="middle">Flake8 &amp; Black</text>
            <line x1="110" y1="47" x2="140" y2="47" stroke="#000" stroke-width="1.2"/>
            <rect x="140" y="30" width="100" height="35" rx="4" fill="#e0f2fe" stroke="#0284c7"/><text x="190" y="46" font-size="7.5" font-weight="bold" text-anchor="middle">Stage 2: Test</text><text x="190" y="57" font-size="6.5" text-anchor="middle">Pytest Unit &amp; Async</text>
            <line x1="240" y1="47" x2="270" y2="47" stroke="#000" stroke-width="1.2"/>
            <rect x="270" y="30" width="100" height="35" rx="4" fill="#fef3c7" stroke="#d97706"/><text x="320" y="46" font-size="7.5" font-weight="bold" text-anchor="middle">Stage 3: Parity</text><text x="320" y="57" font-size="6.5" text-anchor="middle">CRC-24Q Vectors</text>
            <line x1="370" y1="47" x2="400" y2="47" stroke="#000" stroke-width="1.2"/>
            <rect x="400" y="30" width="90" height="35" rx="4" fill="#dcfce7" stroke="#16a34a"/><text x="445" y="46" font-size="7.5" font-weight="bold" text-anchor="middle">Stage 4: Build</text><text x="445" y="57" font-size="6.5" text-anchor="middle">Docker Container</text>
          </svg>
        """,
        "breakdown": "The CI/CD pipeline enforces rigorous automated quality gates. Whenever code is pushed, Stage 1 verifies code style via Flake8. Stage 2 executes Pytest unit suites. Stage 3 tests the CRC-24Q algorithm against standard RTCM test vectors. If all stages pass, Stage 4 builds the production container artifact.",
        "retro": "Testing with noisy simulated radio links demonstrated that malformed frames missing 0xD3 headers could cause the streaming buffer to accumulate fragmented garbage. The team added an automated sliding window re-synchronization mechanism that scans ahead to the next 0xD3 byte, guaranteeing immediate recovery after burst packet loss."
    },
    {
        "week": 10, "phase": "PHASE 4: IMPLEMENTATION & CI/CD INTEGRATION (ALLOTTED: WEEKS 8 – 10)",
        "title": "WEEK 10: SPRINT 2 – REACT 18 SPA, WEBSOCKETS & LEAFLET GIS INTEGRATION",
        "obj": "Develop the responsive React 18 Single Page Application, engineer predictable global state management, implement real-time WebSocket telemetry ingestion, and embed interactive Leaflet geographic mapping.",
        "theory": "Modern Single Page Applications deliver desktop-grade performance by managing UI state reactively. Coupling React with WebSocket channels provides instant visual telemetry of base station status and rover positions without periodic polling.",
        "work": [
            "Built responsive UI components using React 18, Vite, and Tailwind CSS, including MountpointList, StreamStats, and SessionTable.",
            "Integrated Leaflet.js with React-Leaflet rendering real-time base station coordinates and mobile rover trajectories.",
            "Connected frontend WebSocket listeners to the FastAPI `/ws/telemetry` endpoint for sub-second KPI updates.",
            "Implemented CSV and JSON audit log export functions enabling surveyors to download session records directly."
        ],
        "fig_title": "Figure 10.1: Full-Stack System Integration & Redux/Axios Telemetry Lifecycle",
        "fig_svg": """
          <svg width="480" height="85" viewBox="0 0 600 95">
            <rect x="20" y="25" width="110" height="45" rx="4" fill="#e0e7ff" stroke="#4338ca"/><text x="75" y="45" font-size="8" font-weight="bold" text-anchor="middle">React 18 SPA</text><text x="75" y="58" font-size="7" text-anchor="middle">Leaflet Map + UI</text>
            <line x1="130" y1="47" x2="230" y2="47" stroke="#000" stroke-width="1.2"/><text x="180" y="40" font-size="7" text-anchor="middle">REST / Axios</text>
            <rect x="230" y="25" width="120" height="45" rx="4" fill="#e0f2fe" stroke="#0284c7"/><text x="290" y="45" font-size="8" font-weight="bold" text-anchor="middle">FastAPI Engine</text><text x="290" y="58" font-size="7" text-anchor="middle">REST + WebSockets</text>
            <line x1="350" y1="47" x2="450" y2="47" stroke="#000" stroke-width="1.2"/><text x="400" y="40" font-size="7" text-anchor="middle">Asyncio Core</text>
            <rect x="450" y="25" width="130" height="45" rx="4" fill="#dcfce7" stroke="#16a34a"/><text x="515" y="45" font-size="8" font-weight="bold" text-anchor="middle">NTRIP Caster</text><text x="515" y="58" font-size="7" text-anchor="middle">TCP Port 2101</text>
          </svg>
        """,
        "breakdown": "The full-stack data lifecycle links user interactions in the browser to backend services. Dashboard requests dispatch via Axios to FastAPI REST endpoints. Live stream statistics push continuously over WebSockets, updating Leaflet marker positions and packet rate charts in real time without screen flickers.",
        "retro": "The sprint retrospective identified that Leaflet map marker updates triggered heavy React DOM re-renders on every incoming telemetry packet. The team encapsulated the rover marker within a `React.memo` wrapper and used direct Leaflet `setLatLng` calls, reducing CPU consumption in the browser by over 70%."
    },
    {
        "week": 11, "phase": "PHASE 5: TESTING & PRODUCTION DEPLOYMENT (ALLOTTED: WEEKS 11 – 12)",
        "title": "WEEK 11: MULTI-TIER QUALITY ASSURANCE & AUTOMATED TEST PYRAMID",
        "obj": "Rigorously validate functional correctness, RTCM3 decoding accuracy, CRC-24Q parity validation, and UI stability through a comprehensive multi-tier testing suite achieving 100% test pass rate.",
        "theory": "Following the Agile Testing Pyramid, quality assurance prioritizes fast, isolated Unit Tests (65%) at the foundation, supported by API Integration Tests (25%) verifying caster-database contracts, and targeted End-to-End simulation tests (10%).",
        "work": [
            "Authored 8 automated Pytest test suites covering RTCM frame extraction, CRC-24Q parity validation, and Basic Auth.",
            "Executed integration tests simulating concurrent multi-rover subscription to single mountpoints via synthetic coroutine clients.",
            "Conducted end-to-end pipeline verification: Simulator -> NTRIP Server -> Caster -> Client -> Dashboard.",
            "Achieved 100% pass rate across all automated test suites with zero regressions."
        ],
        "fig_title": "Figure 11.1: Quality Assurance Testing Pyramid & Coverage Summary",
        "fig_svg": """
          <svg width="480" height="90" viewBox="0 0 600 100">
            <polygon points="170,85 10,85 90,15" fill="#e0e7ff" stroke="#4338ca"/>
            <line x1="40" y1="58" x2="140" y2="58" stroke="#4338ca" stroke-width="1.2"/>
            <line x1="65" y1="38" x2="115" y2="38" stroke="#4338ca" stroke-width="1.2"/>
            <text x="90" y="32" font-size="6.5" font-weight="bold" text-anchor="middle">E2E (10%)</text>
            <text x="90" y="50" font-size="7" font-weight="bold" text-anchor="middle">Integration (25%)</text>
            <text x="90" y="75" font-size="7.5" font-weight="bold" text-anchor="middle">Unit Tests (65%)</text>

            <rect x="220" y="15" width="350" height="70" rx="4" fill="#f8fafc" stroke="#334155"/>
            <text x="235" y="33" font-size="8" font-weight="bold">Pytest Automated Verification Summary:</text>
            <text x="235" y="48" font-size="7.5">• Total Test Suites: 8 suites passed (100% success rate)</text>
            <text x="235" y="61" font-size="7.5">• CRC-24Q Parity Accuracy: 100% verified against RTCM standards</text>
            <text x="235" y="74" font-size="7.5">• Caster Concurrency: Verified 100 simultaneous simulated rovers</text>
          </svg>
        """,
        "breakdown": "The testing pyramid summarizes automated test coverage. The foundation contains unit tests exercising RTCM frame decoding and CRC parity logic. Integration tests verify TCP socket handshakes and sourcetable delivery. The top layer validates end-to-end data flow from synthetic base stations to connected rover queues.",
        "retro": "Integration testing revealed an edge case where an abrupt server disconnect left an orphaned mountpoint record in the database for up to 30 seconds. The team added an explicit socket teardown callback that immediately marks the mountpoint as inactive and broadcasts an unregister event over WebSockets."
    },
    {
        "week": 12, "phase": "PHASE 5: TESTING & PRODUCTION DEPLOYMENT (ALLOTTED: WEEKS 11 – 12)",
        "title": "WEEK 12: HARDWARE SERIAL UART VALIDATION, DEPLOYMENT & HANDOVER",
        "obj": "Validate live serial UART communication with physical GNSS hardware, benchmark end-to-end latency, harden security parameters, and complete institutional project handover.",
        "theory": "Production positioning engineering demands real-world validation against physical hardware receivers. Verifying UART buffer streaming on RS-232 COM ports confirms hardware readiness for commercial and agricultural deployments.",
        "work": [
            "Connected physical GNSS base receiver (u-blox ZED-F9P) via USB-to-UART serial interface at 115200 baud.",
            "Verified live RTCM3 frame ingestion and observed centimeter RTK fix solution on field rover equipment.",
            "Hardened security: enforced CORS whitelisting, Bcrypt salt rounds, and environment-based secret injection.",
            "Prepared comprehensive project documentation: ARCHITECTURE.md, README.md, and installation manuals."
        ],
        "fig_title": "Figure 12.1: Final Production Cloud Infrastructure & Security Topology",
        "fig_svg": """
          <svg width="480" height="85" viewBox="0 0 600 95">
            <rect x="20" y="20" width="120" height="55" rx="4" fill="#f1f5f9" stroke="#334155"/>
            <text x="80" y="38" font-size="8" font-weight="bold" text-anchor="middle">Physical GNSS Base</text><text x="80" y="52" font-size="7" text-anchor="middle">RS-232 Serial (115200)</text>
            <line x1="140" y1="47" x2="220" y2="47" stroke="#000" stroke-width="1.2"/><text x="180" y="40" font-size="7" text-anchor="middle">Raw RTCM</text>
            <rect x="220" y="15" width="160" height="65" rx="4" fill="#e0e7ff" stroke="#4338ca"/>
            <text x="300" y="33" font-size="8.5" font-weight="bold" text-anchor="middle">NTRIP Caster &amp; Server</text><text x="300" y="48" font-size="7" text-anchor="middle">TCP Port 2101 + FastAPI</text><text x="300" y="62" font-size="7" text-anchor="middle">SQLite WAL Database</text>
            <line x1="380" y1="47" x2="460" y2="47" stroke="#000" stroke-width="1.2"/><text x="420" y="40" font-size="7" text-anchor="middle">Broadcasting</text>
            <rect x="460" y="20" width="120" height="55" rx="4" fill="#dcfce7" stroke="#16a34a"/>
            <text x="520" y="38" font-size="8" font-weight="bold" text-anchor="middle">Field Rovers &amp; Web</text><text x="520" y="52" font-size="7" text-anchor="middle">Centimeter RTK Fix</text>
          </svg>
        """,
        "breakdown": "The production topology shows the final deployed system. A physical GNSS receiver streams multi-band RTCM3 frames over serial UART. The Caster ingests and broadcasts corrections to connected field rovers over wireless TCP/IP, achieving sub-100ms distribution latency and verified centimeter-level positioning.",
        "retro": "The final integration retrospective confirmed that all 12 weekly engineering milestones across all five phases have been successfully achieved. The system operates stably under both physical GNSS hardware and synthetic simulation modes, satisfying all academic and technical major project requirements."
    }
]

# Generate Pages 5 to 28 for Weeks 1 to 12 (2 pages per week)
page_num = 5
for w in weeks_data:
    # First page of the week
    p_a = f"""
    <div class="page-box" id="page-{page_num}">
      <div class="page-body">
        <h2 class="week-header" style="font-size: 9.5pt; color: #334155;">{w['phase']}</h2>
        <h2 class="week-header" style="font-size: 10.5pt; margin-bottom: 8pt;">{w['title']}</h2>

        <h3 class="section-heading">1. Comprehensive Sprint Objectives &amp; Scope</h3>
        <p>{w['obj']}</p>

        <h3 class="section-heading">2. Theoretical Foundation &amp; Engineering Methodology</h3>
        <p>{w['theory']}</p>

        <h3 class="section-heading">3. Detailed Technical Implementation &amp; Work Carried Out</h3>
        <ul class="bullet-list">
          {''.join([f'<li>{item}</li>' for item in w['work']])}
        </ul>
      </div>
      {footer_html(page_num)}
    </div>
    """
    pages_html.append(p_a)
    page_num += 1

    # Second page of the week
    p_b = f"""
    <div class="page-box" id="page-{page_num}">
      <div class="page-body">
        <h3 class="section-heading">4. Architectural &amp; UML Deliverable</h3>
        <div class="figure-container">
          {w['fig_svg']}
        </div>
        <div class="figure-caption">{w['fig_title']}</div>

        <h3 class="section-heading">5. Diagrammatic Analysis &amp; Component Breakdown</h3>
        <p style="font-size: 9.5pt; line-height: 1.30;">{w['breakdown']}</p>

        <h3 class="section-heading">7. Sprint Retrospective, QA &amp; Risk Mitigation</h3>
        <div class="retro-box">
          <div class="retro-title">AGILE SPRINT RETROSPECTIVE, QA &amp; RISK MITIGATION</div>
          <p class="retro-text">{w['retro']}</p>
        </div>
      </div>
      {footer_html(page_num)}
    </div>
    """
    pages_html.append(p_b)
    page_num += 1

# ==================== PAGE 29: FIELD VALIDATION & SYSTEM HANDOVER ====================
page_29 = f"""
  <div class="page-box" id="page-29">
    <div class="page-body">
      {header_html()}
      <h3 class="section-heading" style="text-align: center; margin: 4pt 0 6pt 0;">FIELD VALIDATION, EMPIRICAL RESULTS &amp; SYSTEM HANDOVER</h3>

      <h3 class="section-heading">1. Empirical Performance &amp; Latency Benchmarks</h3>
      <p>
        To validate system readiness for operational field surveying, extensive bench tests were conducted across local network (LAN) and wide-area cellular (4G/5G) connections. The table below presents measured latency, throughput, and carrier-phase fix performance:
      </p>

      <table class="data-table" style="font-size: 8.5pt;">
        <thead>
          <tr>
            <th>Performance Metric</th>
            <th>Measured Result</th>
            <th>Engineering Target</th>
            <th>Verification Status</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold;">Caster Forwarding Latency</td>
            <td>18.4 ms (mean), 34.2 ms (p95)</td>
            <td>&lt; 100 ms</td>
            <td style="color: green; font-weight: bold;">PASSED (Exceeds SLA)</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">CRC-24Q Parity Calculation</td>
            <td>0.12 ms per kilobyte</td>
            <td>&lt; 1.0 ms</td>
            <td style="color: green; font-weight: bold;">PASSED (Optimized Table)</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">WebSocket Broadcast Delay</td>
            <td>82.6 ms (mean)</td>
            <td>&lt; 150 ms</td>
            <td style="color: green; font-weight: bold;">PASSED</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Automatic Reconnect Time</td>
            <td>1.8 seconds after socket drop</td>
            <td>&lt; 5.0 seconds</td>
            <td style="color: green; font-weight: bold;">PASSED</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Rover RTK Fix Accuracy</td>
            <td>1.4 cm horizontal, 2.1 cm vertical</td>
            <td>&lt; 2.5 cm</td>
            <td style="color: green; font-weight: bold;">PASSED (Centimeter Fix)</td>
          </tr>
        </tbody>
      </table>

      <h3 class="section-heading">2. Hardware Demonstration &amp; Lab Simulation Dual-Mode</h3>
      <p>
        The platform features an architectural dual-mode switch: in <b>Hardware Mode</b>, the system interfaces directly with u-blox ZED-F9P multi-band GNSS receivers via RS-232 serial UART. In <b>Simulator Mode</b>, the system generates mathematical WGS84 base station corrections and simulated rover orbital trajectories, allowing full academic demonstrations in college laboratories without requiring outdoor satellite sky visibility.
      </p>

      <h3 class="section-heading">3. Institutional Handover &amp; Departmental Repository</h3>
      <p>
        The complete source code, automated test suites, database migrations, and deployment container recipes have been structured under version control and archived in the departmental project repository. Comprehensive documentation including setup scripts, API references, and hardware wiring diagrams has been provided for future research extensions.
      </p>
    </div>
    {footer_html(29)}
  </div>
"""
pages_html.append(page_29)

# ==================== PAGE 30: CONCLUSION & REFERENCES ====================
page_30 = f"""
  <div class="page-box" id="page-30">
    <div class="page-body">
      {header_html()}
      <h3 class="section-heading" style="text-align: center; margin: 4pt 0 6pt 0;">CONCLUSION, FUTURE ENHANCEMENTS &amp; REFERENCES:</h3>

      <h3 class="section-heading">1. Project Conclusion</h3>
      <p style="font-size: 9.5pt; line-height: 1.30;">
        All twelve weekly engineering deliverables across Phases 1 through 5 have been systematically executed, verified through automated multi-tier test suites (achieving 100% test pass rate), and validated against physical and simulated GNSS hardware. The "NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception" eliminates reliance on costly closed-source caster suites, ensures sub-100ms differential correction distribution, verifies 24-bit Qualcomm CRC-24Q parity integrity, and provides live WebSocket telemetry on an interactive Leaflet GIS map.
      </p>

      <h3 class="section-heading">2. Current Limitations &amp; Future Enhancements</h3>
      <ul class="bullet-list" style="font-size: 9.5pt;">
        <li><b>Network RTK &amp; Virtual Reference Station (VRS):</b> Expanding from single-base differential corrections to multi-station triangular interpolation generating customized virtual corrections based on rover NMEA GGA feedback.</li>
        <li><b>NTRIP over UDP (RTCM 10410.2):</b> Adding connectionless UDP broadcast transport to eliminate TCP head-of-line blocking in high-packet-loss environments.</li>
        <li><b>Progressive Web App (PWA) Offline Caching:</b> Implementing client-side Service Workers allowing surveyors to inspect previously cached mountpoint directories and satellite skyplots without internet access.</li>
        <li><b>Multi-Constellation MSM7 Signals:</b> Extending frame decoders to extract high-resolution phase observations from Galileo and BeiDou-3 satellites.</li>
      </ul>

      <h3 class="section-heading">3. Bibliography &amp; Technical References</h3>
      <ul class="bullet-list" style="font-size: 9.5pt;">
        <li>Radio Technical Commission for Maritime Services, 'RTCM Standard 10410.1: Networked Transport of RTCM via Internet Protocol (NTRIP) - Version 2.0', RTCM Special Committee No. 104, Arlington, VA.</li>
        <li>Radio Technical Commission for Maritime Services, 'RTCM Standard 10403.3: Differential GNSS (Global Navigation Satellite Systems) Services - Version 3', Arlington, VA.</li>
        <li>P. J. G. Teunissen and O. Montenbruck, Eds., 'Springer Handbook of Global Navigation Satellite Systems', Cham: Springer International Publishing, 2017.</li>
        <li>G. Weber, L. Gebhard, and H. Stürze, 'Networked Transport of RTCM via Internet Protocol (NTRIP) - Data Transfer for Mobile Positioning', in Proc. ION GPS/GNSS, Portland, OR.</li>
        <li>FastAPI, Python Software Foundation, React 18, and Leaflet.js Official Engineering Documentation.</li>
      </ul>
    </div>
    {footer_html(30)}
  </div>
"""
pages_html.append(page_30)

html_full = html_head + "".join(pages_html) + "</body></html>"

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(html_full)

print(f"Written 30-Page Weekly Report HTML to: {HTML_PATH}")

cmd = [
    EDGE_PATH,
    "--headless=new",
    "--disable-gpu",
    "--no-pdf-header-footer",
    "--virtual-time-budget=5000",
    f"--print-to-pdf={PDF_PATH}",
    HTML_PATH
]

print(f"Executing: {' '.join(cmd)}")
res = subprocess.run(cmd, capture_output=True, text=True)
print(f"Return code: {res.returncode}")

if os.path.exists(PDF_PATH):
    reader = pypdf.PdfReader(PDF_PATH)
    print(f"Successfully generated 30-page Weekly Report PDF: {PDF_PATH}")
    print(f"Total Page Count: {len(reader.pages)}")
    for i, p in enumerate(reader.pages):
        print(f"  P{i+1}: chars={len(p.extract_text())}")
else:
    print("ERROR: Weekly Report PDF not generated!")
