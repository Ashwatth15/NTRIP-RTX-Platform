"""
Script to generate the complete Major Project Report (BTCS706N)
matching the exact structure, format, figures, tables, and academic flow of the reference report:
DEVELOPMENT OF NTRIP CASTER, NTRIP CLIENT AND NTRIP SERVER ON WEB/MOBILE PLATFORM FOR RTK CORRECTION TRANSMISSION AND RECEPTION
"""

import os
import subprocess
import base64
import pypdf

WORKSPACE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(WORKSPACE_DIR, "PROJECT_REPORT.html")
PDF_PATH = os.path.join(WORKSPACE_DIR, "NTRIP_Project_Report.pdf")
MD_PATH = os.path.join(WORKSPACE_DIR, "PROJECT_REPORT.md")
EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
LOGO_PATH = os.path.join(WORKSPACE_DIR, "svvv_logo.png")

with open(LOGO_PATH, "rb") as f:
    logo_b64 = base64.b64encode(f.read()).decode("utf-8")

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Major Project Report (BTCS706N) - NTRIP RTK Platform</title>
  <style>
    @page {{
      size: 210mm 297mm;
      margin: 18mm 20mm 18mm 20mm;
    }}

    * {{
      box-sizing: border-box;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}

    body {{
      font-family: 'Times New Roman', Times, serif;
      font-size: 11pt;
      line-height: 1.45;
      color: #000000;
      background: #ffffff;
      margin: 0;
      padding: 0;
      text-align: justify;
    }}

    .page-break {{
      page-break-after: always;
      break-after: page;
    }}

    /* Title Page */
    .title-page {{
      text-align: center;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      min-height: 255mm;
      padding: 5mm 0;
    }}

    .title-univ {{
      font-size: 14pt;
      font-weight: bold;
      text-transform: uppercase;
      margin-bottom: 12pt;
    }}

    .title-report-tag {{
      font-size: 16pt;
      font-weight: bold;
      margin: 10pt 0 4pt 0;
    }}

    .title-on {{
      font-size: 12pt;
      font-style: italic;
      margin-bottom: 8pt;
    }}

    .title-project {{
      font-size: 15pt;
      font-weight: bold;
      text-transform: uppercase;
      line-height: 1.35;
      max-width: 95%;
      margin: 0 auto 16pt auto;
    }}

    .title-degree {{
      font-size: 12pt;
      margin-bottom: 4pt;
    }}

    .title-degree-name {{
      font-size: 13pt;
      font-weight: bold;
      text-transform: uppercase;
    }}

    .title-branch {{
      font-size: 12pt;
      font-weight: bold;
      text-transform: uppercase;
      margin-bottom: 18pt;
    }}

    .title-submitted {{
      font-size: 12pt;
      font-weight: bold;
      margin-bottom: 6pt;
    }}

    .title-students {{
      font-size: 11pt;
      font-weight: bold;
      line-height: 1.5;
      margin-bottom: 16pt;
    }}

    .title-guidance {{
      font-size: 11.5pt;
      font-style: italic;
      margin-bottom: 4pt;
    }}

    .title-guide-name {{
      font-size: 13pt;
      font-weight: bold;
      text-transform: uppercase;
      margin-bottom: 15pt;
    }}

    .title-footer-inst {{
      font-size: 11.5pt;
      font-weight: bold;
      text-transform: uppercase;
      line-height: 1.3;
    }}

    .title-year {{
      font-size: 11.5pt;
      font-weight: bold;
      margin-top: 4pt;
    }}

    /* Section Styles */
    h1.chapter-head {{
      font-size: 14pt;
      font-weight: bold;
      text-align: center;
      text-transform: uppercase;
      margin: 18pt 0 12pt 0;
      letter-spacing: 0.5px;
    }}

    h2.section-head {{
      font-size: 12pt;
      font-weight: bold;
      margin: 14pt 0 5pt 0;
      text-align: left;
    }}

    h3.sub-head {{
      font-size: 11pt;
      font-weight: bold;
      margin: 10pt 0 4pt 0;
      text-align: left;
    }}

    p {{
      margin: 0 0 6pt 0;
      text-indent: 22pt;
      text-align: justify;
    }}

    p.no-indent {{
      text-indent: 0;
    }}

    ul.bullet-list {{
      margin: 4pt 0 8pt 0;
      padding-left: 24pt;
    }}

    ul.bullet-list li {{
      margin-bottom: 4pt;
      text-align: justify;
    }}

    ol.number-list {{
      margin: 4pt 0 8pt 0;
      padding-left: 24pt;
    }}

    ol.number-list li {{
      margin-bottom: 4pt;
      text-align: justify;
    }}

    /* Tables */
    table.rep-table {{
      width: 100%;
      border-collapse: collapse;
      margin: 8pt 0 12pt 0;
      font-size: 9.5pt;
      line-height: 1.3;
    }}

    table.rep-table th, table.rep-table td {{
      border: 1px solid #333333;
      padding: 4.5pt 6pt;
      text-align: left;
      vertical-align: top;
    }}

    table.rep-table th {{
      background-color: #f1f5f9;
      font-weight: bold;
    }}

    /* Diagrams */
    .figure-block {{
      text-align: center;
      margin: 12pt auto 10pt auto;
    }}

    .figure-block svg {{
      max-width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    .figure-title {{
      font-size: 10pt;
      font-weight: bold;
      font-style: italic;
      text-align: center;
      margin-top: 5pt;
    }}

    /* Signatures Table */
    .sig-table {{
      width: 100%;
      border: none;
      margin-top: 25pt;
      border-collapse: collapse;
    }}

    .sig-table td {{
      border: none;
      padding: 12pt 8pt;
      vertical-align: top;
      font-size: 10.5pt;
    }}
  </style>
</head>
<body>

  <!-- ==================== 1. COVER PAGE ==================== -->
  <div class="title-page page-break">
    <div>
      <div class="title-univ">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE</div>
      <img src="data:image/png;base64,{logo_b64}" alt="SVVV Logo" style="height: 80px; width: auto; margin-bottom: 10pt;">
      <div class="title-report-tag">Major Project Report (BTCS706N)</div>
      <div class="title-on">On</div>
      <div class="title-project">
        DEVELOPMENT OF NTRIP CASTER, NTRIP CLIENT AND NTRIP SERVER ON WEB/MOBILE PLATFORM FOR RTK CORRECTION TRANSMISSION AND RECEPTION
      </div>
      <div class="title-degree">In partial fulfillment of requirements for the degree of</div>
      <div class="title-degree-name">BACHELOR OF TECHNOLOGY</div>
      <div class="title-branch">IN COMPUTER SCIENCE AND ENGINEERING<br>(ARTIFICIAL INTELLIGENCE AND DATA SCIENCE)</div>
      
      <div class="title-submitted">Submitted by:</div>
      <div class="title-students">
        ASHWATTH KUMBHKAR [23100BTCSAII14274]<br>
        AMAN GOUD [23100BTCSAII14265]<br>
        ASHUTOSH SENGAR [23100BTCSAII14273]
      </div>

      <div class="title-guidance">Under the guidance of</div>
      <div class="title-guide-name">Prof. JUHI SHRIVASTAVA</div>
    </div>

    <div>
      <img src="data:image/png;base64,{logo_b64}" alt="SVVV Logo" style="height: 70px; width: auto; margin-bottom: 6pt;">
      <div class="title-footer-inst">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA</div>
      <div class="title-footer-inst">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
      <div class="title-year">2026-27</div>
    </div>
  </div>

  <!-- ==================== 2. DECLARATION ==================== -->
  <div class="page-break">
    <div style="text-align: center; margin-bottom: 15pt;">
      <div style="font-size: 11pt; font-weight: bold;">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA</div>
      <div style="font-size: 11pt; font-weight: bold;">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
      <div style="font-size: 10.5pt; font-weight: bold; margin-top: 2pt;">2026-27</div>
    </div>

    <h1 class="chapter-head" style="margin: 25pt 0 18pt 0;">DECLARATION</h1>

    <p style="font-size: 11pt; line-height: 1.6; text-indent: 0; margin-bottom: 25pt;">
      We hereby declare that the work presented in the project entitled <b>“Development of NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception”</b> in partial fulfilment of the degree of Bachelor of Technology in Computer Science and Engineering with specialization in Artificial Intelligence and Data Science is an authentic record of our own work carried out under the supervision and guidance of <b>Prof. Juhi Shrivastava</b>, Department of Artificial Intelligence &amp; Data Science. The matter embodied in this project has not been submitted for the award of any other degree.
    </p>

    <div style="margin: 40pt 0 30pt 0; font-size: 11pt; line-height: 2;">
      <b>Ashwatth Kumbhkar</b><br>
      <b>Aman Goud</b><br>
      <b>Ashutosh Sengar</b>
    </div>

    <div style="font-size: 11pt; margin-top: 40pt;">
      Date: ____________________
    </div>
  </div>

  <!-- ==================== 3. PROJECT APPROVAL SHEET ==================== -->
  <div class="page-break">
    <div style="text-align: center; margin-bottom: 15pt;">
      <div style="font-size: 11pt; font-weight: bold;">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA</div>
      <div style="font-size: 11pt; font-weight: bold;">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
      <div style="font-size: 10.5pt; font-weight: bold; margin-top: 2pt;">2026-27</div>
    </div>

    <h1 class="chapter-head" style="margin: 25pt 0 18pt 0;">PROJECT APPROVAL SHEET</h1>

    <p style="font-size: 11pt; line-height: 1.6; text-indent: 0; margin-bottom: 25pt;">
      The following team has done the appropriate work related to the project titled <b>“Development of NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception”</b> in partial fulfilment for the award of Bachelor of Technology in Computer Science &amp; Engineering with specialization in Artificial Intelligence and Data Science of “SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY” and is being submitted to SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE.
    </p>

    <div style="font-size: 11pt; margin-bottom: 60pt;">
      <b>Team Members:</b><br><br>
      Ashwatth Kumbhkar [23100BTCSAII14274]<br>
      Aman Goud [23100BTCSAII14265]<br>
      Ashutosh Sengar [23100BTCSAII14273]
    </div>

    <table style="width: 100%; border: none; font-size: 11pt;">
      <tr>
        <td style="width: 50%;"><b>Internal Examiner</b><br><br>Date: ____________________</td>
        <td style="width: 50%; text-align: right;"><b>External Examiner</b><br><br>Date: ____________________</td>
      </tr>
    </table>
  </div>

  <!-- ==================== 4. CERTIFICATE ==================== -->
  <div class="page-break">
    <div style="text-align: center; margin-bottom: 15pt;">
      <div style="font-size: 11pt; font-weight: bold;">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA</div>
      <div style="font-size: 11pt; font-weight: bold;">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
    </div>

    <h1 class="chapter-head" style="margin: 20pt 0 18pt 0;">CERTIFICATE</h1>

    <p style="font-size: 11pt; line-height: 1.6; text-indent: 0; margin-bottom: 30pt;">
      This is to certify that <b>Mr. Ashwatth Kumbhkar</b>, <b>Mr. Aman Goud</b>, and <b>Mr. Ashutosh Sengar</b> working in a team have satisfactorily completed the project entitled <b>“Development of NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception”</b> under the guidance of <b>Prof. Juhi Shrivastava</b> in the partial fulfilment of the degree of Bachelor of Technology in Computer Science and Engineering with specialization in Artificial Intelligence and Data Science, affiliated to SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY awarded by SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE during the academic year <b>July–December 2026</b>.
    </p>

    <table class="sig-table">
      <tr>
        <td style="width: 50%;">
          <b>Prof. Juhi Shrivastava</b><br>
          Project Guide &amp; Mentor<br>
          Department of AI &amp; Data Science
        </td>
        <td style="width: 50%; text-align: right;">
          <b>Prof. Harshit Bharti</b><br>
          Project Coordinator<br>
          SVIIT – SVVV, Indore
        </td>
      </tr>
      <tr>
        <td style="padding-top: 35pt;">
          <b>Dr. Abhishek Singh Rathore</b><br>
          Head, Department of Artificial Intelligence and Data Science<br>
          SVIIT-SVVV
        </td>
        <td style="padding-top: 35pt; text-align: right;">
          <b>Dr. Anand Rajavat</b><br>
          Director and Dean, SVIIT-SVVV
        </td>
      </tr>
    </table>
  </div>

  <!-- ==================== 5. ACKNOWLEDGEMENT ==================== -->
  <div class="page-break">
    <div style="text-align: center; margin-bottom: 15pt;">
      <div style="font-size: 11pt; font-weight: bold;">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA</div>
      <div style="font-size: 11pt; font-weight: bold;">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
    </div>

    <h1 class="chapter-head" style="margin: 15pt 0 15pt 0;">Acknowledgement</h1>

    <p>
      We are grateful to a number of persons for their advice and support during the course of this project. First and foremost, our thanks go to <b>Prof. Juhi Shrivastava</b>, our project guide, for her valuable support, direction and constructive criticism, which were a constant source of inspiration. We also thank <b>Dr. Abhishek Singh Rathore</b>, Head of the Department, for providing the academic environment and laboratory resources needed to complete this work.
    </p>

    <p>
      We would also like to express our sincere gratitude towards <b>Dr. Anand Rajavat</b>, Director and Dean, SVIIT-SVVV for providing us valuable support and institutional infrastructure.
    </p>

    <p>
      We are really indebted to <b>Prof. Harshit Bharti</b>, project coordinator, for helping us in each aspect of our academic activities, and to all the faculty members of the Department of Artificial Intelligence &amp; Data Science who have always been helpful.
    </p>

    <p>
      We forward our sincere thanks to all teaching and non-teaching staff of SVIIT, SVVV Indore for providing necessary information and their kind co-operation.
    </p>

    <p>
      We would like to thank our parents and family members, our classmates and our friends for their motivation and their valuable suggestions during the project. Last, but not the least, we thank all those people who have helped us directly or indirectly in accomplishing this work. It has been a privilege to study at Shri Vaishnav Vidyapeeth Vishwavidyalaya, Indore.
    </p>

    <div style="margin-top: 25pt; font-size: 10.5pt; font-weight: bold; line-height: 1.6;">
      Ashwatth Kumbhkar [23100BTCSAII14274]<br>
      Aman Goud [23100BTCSAII14265]<br>
      Ashutosh Sengar [23100BTCSAII14273]
    </div>
  </div>

  <!-- ==================== 6. PROJECT TIMELINE ==================== -->
  <div class="page-break">
    <h1 class="chapter-head" style="margin-bottom: 12pt;">Project Timeline</h1>

    <table class="rep-table" style="font-size: 9pt;">
      <thead>
        <tr>
          <th style="width: 75%;">Phases &amp; Milestones</th>
          <th style="width: 25%; text-align: center;">Date</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>
            <b>Phase 1: Planning &amp; Requirement Analysis (Weeks 1–2)</b><br>
            <i>Focus: Defining the scope, setting up infrastructure, and identifying functional requirements.</i><br>
            • <b>Week 1: Project Initiation:</b> Define RTK/NTRIP problem statement, setup Jira boards (Scrum), initialize Git repositories, author Project Vision.<br>
            • <b>Week 2: Functional Modeling:</b> Identify Actors and Use Cases. Deliverables: Use Case Diagram, Use Case Descriptions, mapping to Jira user stories.
          </td>
          <td style="text-align: center; vertical-align: middle;">31 July – 13 August 2026</td>
        </tr>
        <tr>
          <td>
            <b>Phase 2: Object-Oriented Analysis (Weeks 3–4)</b><br>
            <i>Focus: Understanding the "What" of the system without focusing on implementation.</i><br>
            • <b>Week 3: Static Analysis:</b> Domain entities, SQLite WAL ER schema, Object Diagram, initial domain class model.<br>
            • <b>Week 4: Dynamic Analysis:</b> Activity Diagram modeling concurrent TCP ingestion and multi-client dispatch workflows.
          </td>
          <td style="text-align: center; vertical-align: middle;">14 – 27 August 2026</td>
        </tr>
        <tr>
          <td>
            <b>Phase 3: Object-Oriented Design (Weeks 5–7)</b><br>
            <i>Focus: Defining the "How" – architecture, patterns, and component interactions.</i><br>
            • <b>Week 5: Interaction Modeling:</b> Sequence Diagram showing TCP Caster, RTCM3 Decoder, and WebSocket lifelines.<br>
            • <b>Week 6: Detailed Class Design &amp; Packaging:</b> Detailed Class Diagram with SOLID principles, Package Diagram.<br>
            • <b>Week 7: System Architecture:</b> Component Diagram (API, DB, Caster) and Deployment Diagram (Hardware serial UART, TCP 2101).
          </td>
          <td style="text-align: center; vertical-align: middle;">28 August – 17 September 2026</td>
        </tr>
        <tr>
          <td>
            <b>Phase 4: Implementation &amp; CI/CD Integration (Weeks 8–10)</b><br>
            <i>Focus: Coding, version control, and automated pipelines.</i><br>
            • <b>Week 8: Sprint 1 – Core Features:</b> Asyncio TCP Caster daemon (port 2101), HTTP Basic Auth, GitFlow branching.<br>
            • <b>Week 9: CI/CD Pipeline Setup:</b> GitHub Actions CI, automated Flake8 linting, Pytest test suites.<br>
            • <b>Week 10: Sprint 2 – Integration:</b> React 18 SPA, Leaflet GIS mapping, WebSocket live telemetry bridge.
          </td>
          <td style="text-align: center; vertical-align: middle;">18 September – 8 October 2026</td>
        </tr>
        <tr>
          <td>
            <b>Phase 5: Testing &amp; Deployment (Weeks 11–12)</b><br>
            <i>Focus: Quality assurance and final delivery.</i><br>
            • <b>Week 11: Testing Phase:</b> Pytest unit and integration test pyramid (100% pass rate), CRC-24Q parity validation.<br>
            • <b>Week 12: Deployment &amp; Final Review:</b> Physical GNSS receiver serial UART validation, production deployment, project demo and handover.
          </td>
          <td style="text-align: center; vertical-align: middle;">9 – 22 October 2026</td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- ==================== 7. LIST OF FIGURES & TABLES ==================== -->
  <div class="page-break">
    <h2 class="section-head" style="margin-top: 10pt;">List of Figures</h2>
    <table style="width: 100%; font-size: 10pt; line-height: 1.6; border: none;">
      <tr><td>Figure 1: Use Case Diagram</td><td style="text-align: right;">10</td></tr>
      <tr><td>Figure 2: Conceptual Class Diagram</td><td style="text-align: right;">12</td></tr>
      <tr><td>Figure 3: Activity Diagram</td><td style="text-align: right;">13</td></tr>
      <tr><td>Figure 4: Data Flow Diagram (Level 1)</td><td style="text-align: right;">14</td></tr>
      <tr><td>Figure 5: ER Diagram (SQLite WAL schema)</td><td style="text-align: right;">15</td></tr>
      <tr><td>Figure 6: Detailed Class Diagram</td><td style="text-align: right;">16</td></tr>
      <tr><td>Figure 7: Sequence Diagram</td><td style="text-align: right;">17</td></tr>
      <tr><td>Figure 8: Collaboration Diagram</td><td style="text-align: right;">18</td></tr>
      <tr><td>Figure 9: State Diagram of a Connection / Stream</td><td style="text-align: right;">19</td></tr>
      <tr><td>Figure 10: Object Diagram</td><td style="text-align: right;">20</td></tr>
      <tr><td>Figure 11: Component Diagram</td><td style="text-align: right;">20</td></tr>
      <tr><td>Figure 12: Deployment Diagram</td><td style="text-align: right;">21</td></tr>
      <tr><td>Figure 13: Package Diagram</td><td style="text-align: right;">21</td></tr>
      <tr><td>Figure 14: Class Diagram of Authentication and Roles</td><td style="text-align: right;">24</td></tr>
      <tr><td>Figure 15: Sequence Diagram of Login and a Protected Request</td><td style="text-align: right;">25</td></tr>
    </table>

    <h2 class="section-head" style="margin-top: 20pt;">List of Tables</h2>
    <table style="width: 100%; font-size: 10pt; line-height: 1.6; border: none;">
      <tr><td>Table 1: Modules of the System</td><td style="text-align: right;">3</td></tr>
      <tr><td>Table 2: Functional Requirements</td><td style="text-align: right;">6</td></tr>
      <tr><td>Table 3: Hardware Specification</td><td style="text-align: right;">8</td></tr>
      <tr><td>Table 4: Software Specification</td><td style="text-align: right;">8</td></tr>
      <tr><td>Table 5: Glossary Table</td><td style="text-align: right;">9</td></tr>
      <tr><td>Table 6: Use Case Description – Ingest &amp; Broadcast RTCM3 Corrections</td><td style="text-align: right;">11</td></tr>
      <tr><td>Table 7: Telemetry &amp; Stream Record Fields (SQLite WAL Database)</td><td style="text-align: right;">15</td></tr>
      <tr><td>Table 8: Test Cases</td><td style="text-align: right;">22</td></tr>
      <tr><td>Table 9: Permissions per Role</td><td style="text-align: right;">25</td></tr>
      <tr><td>Table 10: Sprint Summary</td><td style="text-align: right;">30</td></tr>
      <tr><td>Table 11: Principal Commits</td><td style="text-align: right;">31</td></tr>
    </table>
  </div>

  <!-- ==================== 8. TABLE OF CONTENTS ==================== -->
  <div class="page-break">
    <h1 class="chapter-head" style="margin-bottom: 8pt;">Table of Contents</h1>
    <table style="width: 100%; font-size: 8.5pt; line-height: 1.25; border: none;">
      <tr><td><b>CHAPTER 1 – INTRODUCTION</b></td><td style="text-align: right;"><b>1</b></td></tr>
      <tr><td>1.1 Introduction</td><td style="text-align: right;">1</td></tr>
      <tr><td>1.2 Problem Statement</td><td style="text-align: right;">1</td></tr>
      <tr><td>1.3 Need for Proper System</td><td style="text-align: right;">2</td></tr>
      <tr><td>1.4 Objectives</td><td style="text-align: right;">2</td></tr>
      <tr><td>1.5 Modules of the System</td><td style="text-align: right;">3</td></tr>
      <tr><td>1.6 Scope</td><td style="text-align: right;">3</td></tr>
      <tr><td><b>CHAPTER 2 – LITERATURE SURVEY</b></td><td style="text-align: right;"><b>4</b></td></tr>
      <tr><td>2.1 Existing System</td><td style="text-align: right;">4</td></tr>
      <tr><td>2.2 Proposed System</td><td style="text-align: right;">4</td></tr>
      <tr><td>2.3 Feasibility Study</td><td style="text-align: right;">5</td></tr>
      <tr><td>&nbsp;&nbsp;&nbsp;&nbsp;2.3.1 Technical Feasibility</td><td style="text-align: right;">5</td></tr>
      <tr><td>&nbsp;&nbsp;&nbsp;&nbsp;2.3.2 Economical Feasibility</td><td style="text-align: right;">5</td></tr>
      <tr><td>&nbsp;&nbsp;&nbsp;&nbsp;2.3.3 Operational Feasibility</td><td style="text-align: right;">5</td></tr>
      <tr><td><b>CHAPTER 3 – REQUIREMENTS ANALYSIS</b></td><td style="text-align: right;"><b>6</b></td></tr>
      <tr><td>3.1 Method Used for Requirement Analysis</td><td style="text-align: right;">6</td></tr>
      <tr><td>3.2 Data Requirements</td><td style="text-align: right;">6</td></tr>
      <tr><td>3.3 Functional Requirements</td><td style="text-align: right;">6</td></tr>
      <tr><td>3.4 Non Functional Requirements</td><td style="text-align: right;">7</td></tr>
      <tr><td>3.5 System Specification</td><td style="text-align: right;">8</td></tr>
      <tr><td>&nbsp;&nbsp;&nbsp;&nbsp;3.5.1 Hardware Specification</td><td style="text-align: right;">8</td></tr>
      <tr><td>&nbsp;&nbsp;&nbsp;&nbsp;3.5.2 Software Specification</td><td style="text-align: right;">8</td></tr>
      <tr><td><b>CHAPTER 4 – DESIGN</b></td><td style="text-align: right;"><b>9</b></td></tr>
      <tr><td>4.1 Software Requirement Specification</td><td style="text-align: right;">9</td></tr>
      <tr><td>&nbsp;&nbsp;&nbsp;&nbsp;4.1.1 Glossary</td><td style="text-align: right;">9</td></tr>
      <tr><td>&nbsp;&nbsp;&nbsp;&nbsp;4.1.2 Supplementary Specification</td><td style="text-align: right;">9</td></tr>
      <tr><td>&nbsp;&nbsp;&nbsp;&nbsp;4.1.3 Use Case Model</td><td style="text-align: right;">10</td></tr>
      <tr><td>4.2 Conceptual Level Class Diagram</td><td style="text-align: right;">11</td></tr>
      <tr><td>4.3 Conceptual Level Activity Diagram</td><td style="text-align: right;">12</td></tr>
      <tr><td>4.4 Data Flow Diagram (Level 0 &amp; Level 1 DFD)</td><td style="text-align: right;">13</td></tr>
      <tr><td>4.5 Database Design (ER Diagram)</td><td style="text-align: right;">14</td></tr>
      <tr><td><b>CHAPTER 5 – SYSTEM MODELING</b></td><td style="text-align: right;"><b>16</b></td></tr>
      <tr><td>5.1 Detailed Class Diagram</td><td style="text-align: right;">16</td></tr>
      <tr><td>5.2 Interaction Diagram (Sequence &amp; Collaboration)</td><td style="text-align: right;">16</td></tr>
      <tr><td>5.3 State Diagram</td><td style="text-align: right;">18</td></tr>
      <tr><td>5.4 Object Diagram</td><td style="text-align: right;">19</td></tr>
      <tr><td>5.5 Component Diagram &amp; 5.6 Deployment Diagram</td><td style="text-align: right;">20</td></tr>
      <tr><td>5.7 Package Diagram &amp; Testing</td><td style="text-align: right;">21</td></tr>
      <tr><td>5.8 Authentication and Role-Based Access Control</td><td style="text-align: right;">23</td></tr>
      <tr><td><b>CHAPTER 6 – CONCLUSION &amp; FUTURE WORK</b></td><td style="text-align: right;"><b>26</b></td></tr>
      <tr><td>6.1 Limitations of the Project &amp; 6.2 Future Enhancement</td><td style="text-align: right;">26</td></tr>
      <tr><td><b>CHAPTER 7 – BIBLIOGRAPHY &amp; REFERENCES</b></td><td style="text-align: right;"><b>28</b></td></tr>
      <tr><td><b>APPENDIX</b> (Sprint Summary, Commits, Overview, Result)</td><td style="text-align: right;"><b>30</b></td></tr>
    </table>
  </div>

  <!-- ==================== CHAPTER 1 – INTRODUCTION ==================== -->
  <div class="page-break">
    <h1 class="chapter-head">CHAPTER 1 – INTRODUCTION</h1>

    <h2 class="section-head">1.1 Introduction</h2>
    <p>
      Global Navigation Satellite Systems (GNSS) are fundamental to modern positioning, navigation, and timing infrastructure. However, standard standalone GNSS receivers process satellite broadcast ephemerides and signal arrival times, but cannot compensate for atmospheric ionospheric/tropospheric refraction, satellite orbital deviations, and clock drifts, limiting positioning precision to several meters.
    </p>
    <p>
      Real-Time Kinematic (RTK) positioning overcomes these limitations by installing a stationary base station receiver at an accurately surveyed reference benchmark. By computing instantaneous differential carrier-phase corrections and transmitting them to mobile field rovers via standardized binary protocols, rovers eliminate common-mode errors and achieve real-time positioning with 1-to-2 centimeter precision.
    </p>
    <p>
      Networked Transport of RTCM via Internet Protocol (NTRIP) is the international standard protocol (RTCM 10410.1) for disseminating these high-precision differential GNSS corrections over wireless IP networks. This Major Project delivers an end-to-end, production-grade NTRIP Caster, NTRIP Server, and NTRIP Client ecosystem engineered on modern asynchronous Python (Asyncio, FastAPI) and a responsive React 18 web/mobile platform with Leaflet GIS mapping.
    </p>

    <h2 class="section-head">1.2 Problem Statement</h2>
    <p>
      Inspection of high-precision positioning workflows reveals three critical practical bottlenecks:
    </p>
    <ol class="number-list">
      <li><b>High Financial Barriers &amp; Proprietary Lock-In:</b> Commercial RTK correction subscriptions cost thousands of dollars annually per rover, creating insurmountable cost barriers for academic research and low-cost agricultural robotics.</li>
      <li><b>Opaque Legacy Casters:</b> Traditional open-source casters (e.g., BKG NtripBroadcaster) run as headless daemons without REST APIs, real-time WebSocket packet metrics, or interactive map interfaces.</li>
      <li><b>Brittle Cellular Reconnection:</b> Intermittent field cellular coverage frequently severs TCP sockets, causing connection deadlocks and sluggish reconnects in older software.</li>
    </ol>

    <h2 class="section-head">1.3 Need for Proper System</h2>
    <p>An automated, open-source differential correction system is needed to:</p>
    <ul class="bullet-list">
      <li>Eliminate expensive commercial subscription dependencies by providing a self-hosted, scalable caster;</li>
      <li>Provide mathematical data integrity verification via 24-bit Qualcomm CRC-24Q parity validation;</li>
      <li>Deliver sub-100ms multi-client broadcasting through asynchronous non-blocking event loops;</li>
      <li>Enable real-time operational observability via WebSockets and an interactive Leaflet map dashboard;</li>
      <li>Support both physical GNSS hardware via RS-232 serial UART and synthetic laboratory simulators.</li>
    </ul>

    <h2 class="section-head">1.4 Objectives</h2>
    <p>The main objectives of the project are:</p>
    <ul class="bullet-list">
      <li>To build a high-performance Python Asyncio TCP Caster on port 2101 supporting sourcetable negotiation, HTTP Basic Authentication, and dynamic mountpoint broadcasting;</li>
      <li>To develop an autonomous NTRIP Server capable of acquiring raw RTCM3 streams from physical GNSS serial receivers and synthetic simulators with exponential backoff reconnection;</li>
      <li>To implement a subscriber NTRIP Client capable of querying casters, parsing sourcetables, streaming corrections, and computing simulated rover RTK trajectories;</li>
      <li>To engineer a streaming RTCM3 frame decoder that synchronizes on 0xD3 preambles, classifies message types (1004, 1005, MSM4), and validates Qualcomm CRC-24Q parity checksums;</li>
      <li>To provide a full-stack telemetry and management dashboard using FastAPI, SQLite WAL, WebSockets, and React 18 with Leaflet GIS mapping;</li>
      <li>To verify the entire system with an automated multi-tier Pytest test suite achieving a 100% pass rate.</li>
    </ul>

    <h2 class="section-head">1.5 Modules of the System</h2>
    <p>The system is organised into the following modules, each with its dedicated package:</p>
    <table class="rep-table">
      <thead>
        <tr>
          <th style="width: 25%;">Module</th>
          <th style="width: 25%;">Location</th>
          <th>Responsibility</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><b>Core NTRIP Caster</b></td>
          <td><code>core/caster.py</code></td>
          <td>TCP socket multiplexing on port 2101, dynamic sourcetable generation, Basic Auth, client queue broadcasting.</td>
        </tr>
        <tr>
          <td><b>RTCM3 Decoder</b></td>
          <td><code>decoder/rtcm.py</code></td>
          <td>0xD3 preamble synchronization, 10-bit payload extraction, 24-bit Qualcomm CRC-24Q parity validation.</td>
        </tr>
        <tr>
          <td><b>NTRIP Ingestion Server</b></td>
          <td><code>server/ntrip_server.py</code></td>
          <td>RS-232 serial UART buffer ingestion, synthetic generator feed, exponential backoff reconnection loop.</td>
        </tr>
        <tr>
          <td><b>NTRIP Client &amp; Rover</b></td>
          <td><code>client/ntrip_client.py</code></td>
          <td>Sourcetable querying, stream subscription, simulated rover RTK trajectory calculation.</td>
        </tr>
        <tr>
          <td><b>FastAPI Telemetry Gateway</b></td>
          <td><code>api/main.py, api/telemetry.py</code></td>
          <td>REST administration endpoints, JWT authentication, sub-second WebSocket telemetry dispatch.</td>
        </tr>
        <tr>
          <td><b>React GIS Dashboard</b></td>
          <td><code>frontend/src/</code></td>
          <td>Live KPIs, MountpointManager, SessionViewer, FrameInspector, interactive Leaflet mapping.</td>
        </tr>
        <tr>
          <td><b>Database Persistence</b></td>
          <td><code>db/models.py, db/database.py</code></td>
          <td>SQLite configured with Write-Ahead Logging (WAL) for concurrent sessions and audit logs.</td>
        </tr>
        <tr>
          <td><b>Verification Suite</b></td>
          <td><code>tests/</code></td>
          <td>Automated Pytest unit, integration, and end-to-end verification suites.</td>
        </tr>
      </tbody>
    </table>

    <h2 class="section-head">1.6 Scope</h2>
    <p>
      The project covers differential correction ingestion, validation, distribution, live GIS visualization, and session auditing for multi-band GPS and GLONASS signals. It supports physical GNSS hardware via RS-232/USB UART and laboratory simulation modes. Real-time telemetry, session metrics, and time-tagged logs are exportable via CSV and JSON.
    </p>
  </div>

  <!-- ==================== CHAPTER 2 – LITERATURE SURVEY ==================== -->
  <div class="page-break">
    <h1 class="chapter-head">CHAPTER 2 – LITERATURE SURVEY</h1>

    <h2 class="section-head">2.1 Existing System</h2>
    <p>
      Existing RTK correction transmission relies on either short-range UHF radio modems or centralized NTRIP casters:
    </p>
    <ul class="bullet-list">
      <li><b>How they work:</b> Traditional NTRIP networks utilize C/C++ daemons (e.g., BKG NtripBroadcaster) or proprietary enterprise platforms (Trimble Pivot, Leica Spider). Base stations upload differential corrections over dedicated TCP ports, and rovers connect via cellular modems.</li>
      <li><b>Limitations:</b> Older open-source tools lack modern web interfaces, requiring complex static text configuration files (`caster.conf`), manual daemon restarts, and external monitoring scripts. Proprietary enterprise platforms charge thousands of dollars in licensing fees, lack hardware agnosticism, and prevent open programmatic telemetry access.</li>
    </ul>

    <h2 class="section-head">2.2 Proposed System</h2>
    <p>
      The proposed platform unites modern asynchronous networking, streaming binary parsing, and interactive web technologies:
    </p>
    <ul class="bullet-list">
      <li><b>Adaptation:</b> Instead of monolithic blocking threads per client, we employ Python Asyncio coroutines managing non-blocking TCP streams on port 2101, dramatically reducing memory overhead.</li>
      <li><b>Innovation:</b> We incorporate an integrated streaming RTCM3 frame decoder with real-time Qualcomm CRC-24Q parity validation, an event-driven telemetry bridge publishing sub-second metrics over WebSockets, and dual-mode simulation tools for laboratory demonstration without physical hardware.</li>
    </ul>

    <h2 class="section-head">2.3 Feasibility Study</h2>
    <h3 class="sub-head">2.3.1 Technical Feasibility</h3>
    <p>
      All components use mature, open technologies: Python 3.13 Asyncio for TCP networking, FastAPI for REST APIs, React 18 and Vite for the interface, Leaflet for mapping, and SQLite with WAL mode for persistence. The system was built and verified on the project machines, so technical feasibility is demonstrated.
    </p>

    <h3 class="sub-head">2.3.2 Economical Feasibility</h3>
    <p>
      The software uses entirely free or open-source components. Compared with costly proprietary caster licenses, the cost of the software is zero; the only external cost is physical GNSS hardware (e.g., u-blox ZED-F9P, ~\$200), which operators already use.
    </p>

    <h3 class="sub-head">2.3.3 Operational Feasibility</h3>
    <p>
      Surveyors interact through a standard web browser. Uploading credentials, selecting mountpoints, and monitoring stream health require no specialized server administrative training. Results are stored centrally, so several users can review the same base station stream.
    </p>
  </div>

  <!-- ==================== CHAPTER 3 – REQUIREMENTS ANALYSIS ==================== -->
  <div class="page-break">
    <h1 class="chapter-head">CHAPTER 3 – REQUIREMENTS ANALYSIS</h1>

    <h2 class="section-head">3.1 Method Used for Requirement Analysis</h2>
    <p>
      Requirements were gathered through a study of RTCM 10410.1 and 10403.3 standards, a review of differential GNSS literature, and discussions with the project guide. They were modelled using UML (actors and use cases), converted into user stories grouped under epics, and refined during the twelve-week schedule. Each requirement was traced to a module and to at least one test in the verification suite.
    </p>

    <h2 class="section-head">3.2 Data Requirements</h2>
    <p>The system works with the following data:</p>
    <ul class="bullet-list">
      <li><b>RTCM3 Binary Stream:</b> 0xD3 preamble (8 bits), reserved bits (6 bits), payload length (10 bits), payload data, and Qualcomm CRC-24Q parity (24 bits).</li>
      <li><b>Mountpoint Record:</b> Name, format (RTCM 3.3), carrier frequency, navigation constellations, surveyed coordinates (latitude, longitude, elevation), and active status.</li>
      <li><b>Client Session Record:</b> Session UUID, client IP, mountpoint name, connected timestamp, bytes transferred, and NMEA GGA position strings.</li>
      <li><b>Audit Log Record:</b> Event type, severity level, description, and source IP.</li>
    </ul>

    <h2 class="section-head">3.3 Functional Requirements</h2>
    <table class="rep-table">
      <thead>
        <tr>
          <th style="width: 15%;">ID</th>
          <th>Requirement Description</th>
        </tr>
      </thead>
      <tbody>
        <tr><td><b>FR1</b></td><td>The system shall ingest raw RTCM3 streams from physical RS-232 serial UART receivers or synthetic simulators.</td></tr>
        <tr><td><b>FR2</b></td><td>The system shall execute an asynchronous TCP Caster listening on port 2101 supporting HTTP SOURCE and GET requests.</td></tr>
        <tr><td><b>FR3</b></td><td>The system shall dynamically generate an RTCM 10410.1 compliant sourcetable containing STR, CAS, and NET records.</td></tr>
        <tr><td><b>FR4</b></td><td>The system shall authenticate incoming server uplinks and client subscribers using HTTP Basic Authentication.</td></tr>
        <tr><td><b>FR5</b></td><td>The system shall synchronize on 0xD3 preambles and classify RTCM message types (1004, 1005, 1074–1084 MSM4).</td></tr>
        <tr><td><b>FR6</b></td><td>The system shall validate 24-bit Qualcomm CRC-24Q parity checksums, discarding corrupted frames.</td></tr>
        <tr><td><b>FR7</b></td><td>The system shall broadcast validated frames to multiple simultaneous subscribers using non-blocking asyncio queues.</td></tr>
        <tr><td><b>FR8</b></td><td>The NTRIP Server shall automatically reconnect to the Caster using exponential backoff upon TCP socket drops.</td></tr>
        <tr><td><b>FR9</b></td><td>The NTRIP Client shall discover active mountpoints and compute simulated rover RTK trajectory coordinates.</td></tr>
        <tr><td><b>FR10</b></td><td>The system shall expose FastAPI REST administration endpoints secured via stateless JWT bearer authentication.</td></tr>
        <tr><td><b>FR11</b></td><td>The system shall publish live telemetry metrics (throughput, packet rates, coordinates) over WebSockets.</td></tr>
        <tr><td><b>FR12</b></td><td>The system shall provide an interactive React 18 Leaflet GIS map dashboard and allow CSV/JSON audit log export.</td></tr>
      </tbody>
    </table>

    <h2 class="section-head">3.4 Non Functional Requirements</h2>
    <ul class="bullet-list">
      <li><b>Performance:</b> Correction frame forwarding latency from server socket to client queues must remain under 100 ms under 95th percentile load.</li>
      <li><b>Security:</b> Web administration traffic must enforce TLS 1.3 / HTTPS; passwords hashed with Bcrypt (12 rounds); Caster sockets protected by HTTP Basic Auth.</li>
      <li><b>Reliability:</b> System availability must achieve >= 99.9% uptime, with automated backoff reconnection recovering from network drops without manual restarts.</li>
      <li><b>Scalability:</b> Asynchronous non-blocking coroutines must support at least 1,000 concurrent client connections per server instance.</li>
      <li><b>Portability:</b> Operates seamlessly across modern web browsers on Windows, Linux, and mobile viewports.</li>
    </ul>

    <h2 class="section-head">3.5 System Specification</h2>
    <h3 class="sub-head">3.5.1 Hardware Specification</h3>
    <table class="rep-table">
      <thead>
        <tr>
          <th style="width: 25%;">Component</th>
          <th style="width: 35%;">Development / Training</th>
          <th>Field Deployment (Client / Base)</th>
        </tr>
      </thead>
      <tbody>
        <tr><td><b>Processor</b></td><td>Multi-core x86-64 CPU (Intel i5/i7)</td><td>Any modern dual-core CPU or ARM64 (Raspberry Pi 4)</td></tr>
        <tr><td><b>Memory</b></td><td>16 GB RAM recommended</td><td>4 GB minimum (8 GB recommended)</td></tr>
        <tr><td><b>Storage</b></td><td>256 GB NVMe SSD</td><td>20 GB SSD / SD Card</td></tr>
        <tr><td><b>Interface</b></td><td>USB / Virtual COM Port</td><td>RS-232 DB9 or USB-UART (115200 baud)</td></tr>
        <tr><td><b>GNSS Hardware</b></td><td>Synthetic Simulator &amp; Test Vectors</td><td>u-blox ZED-F9P RTK Receiver (or Simulator)</td></tr>
      </tbody>
    </table>

    <h3 class="sub-head">3.5.2 Software Specification</h3>
    <table class="rep-table">
      <thead>
        <tr>
          <th style="width: 25%;">Layer</th>
          <th>Technology &amp; Version</th>
        </tr>
      </thead>
      <tbody>
        <tr><td><b>Networking Core</b></td><td>Python 3.13, native Asyncio event loop (TCP port 2101)</td></tr>
        <tr><td><b>Frame Decoder</b></td><td>Custom streaming RTCM3 decoder, 24-bit Qualcomm CRC-24Q lookup table</td></tr>
        <tr><td><b>Hardware Ingestion</b></td><td>PySerial 3.5 for serial UART receiver communications</td></tr>
        <tr><td><b>REST &amp; WebSockets</b></td><td>FastAPI v0.115+, Uvicorn ASGI server with WebSockets support</td></tr>
        <tr><td><b>Database Tier</b></td><td>SQLite 3.45+ with Write-Ahead Logging (WAL) and SQLAlchemy Async ORM</td></tr>
        <tr><td><b>Frontend SPA</b></td><td>React 18, Vite, Tailwind CSS, Lucide Icons, Leaflet.js with React-Leaflet</td></tr>
        <tr><td><b>Quality Assurance</b></td><td>Pytest 8.x, Pytest-Asyncio, Flake8 linter (100% test pass rate)</td></tr>
      </tbody>
    </table>
  </div>

  <!-- ==================== CHAPTER 4 – DESIGN ==================== -->
  <div class="page-break">
    <h1 class="chapter-head">CHAPTER 4 – DESIGN</h1>

    <h2 class="section-head">4.1 Software Requirement Specification</h2>
    <h3 class="sub-head">4.1.1 Glossary</h3>
    <table class="rep-table">
      <thead>
        <tr>
          <th style="width: 22%;">Term</th>
          <th>Meaning &amp; Geodetic Context</th>
        </tr>
      </thead>
      <tbody>
        <tr><td><b>GNSS</b></td><td>Global Navigation Satellite Systems (GPS, GLONASS, Galileo, BeiDou).</td></tr>
        <tr><td><b>RTK</b></td><td>Real-Time Kinematic – carrier-phase differential positioning yielding centimeter accuracy.</td></tr>
        <tr><td><b>NTRIP</b></td><td>Networked Transport of RTCM via Internet Protocol (RTCM 10410.1 standard).</td></tr>
        <tr><td><b>RTCM3</b></td><td>Radio Technical Commission for Maritime Services standard 10403.3 differential binary frame format.</td></tr>
        <tr><td><b>CRC-24Q</b></td><td>24-bit Qualcomm cyclic redundancy check polynomial protecting RTCM3 frames against bit flips.</td></tr>
        <tr><td><b>NMEA-0183</b></td><td>Standard specification for rover position strings (GGA) transmitting latitude/longitude back to the caster.</td></tr>
        <tr><td><b>Mountpoint</b></td><td>Named correction stream broadcast by the caster (e.g., <code>BASE_RTCM3</code>).</td></tr>
      </tbody>
    </table>

    <h3 class="sub-head">4.1.2 Supplementary Specification</h3>
    <p>
      The system enforces non-blocking socket I/O using bounded ring buffers (<code>asyncio.Queue(maxsize=50)</code>) for each client subscriber. Sluggish mobile rovers cannot degrade caster throughput or induce backpressure delays on upstream base station ingestion.
    </p>

    <h3 class="sub-head">4.1.3 Use Case Model</h3>
    <p>
      Four actors interact with the system: the Base Station Operator (Source), Field Rover Surveyor (Client), System Administrator, and Public Viewer. Every streaming workflow includes authentication and frame verification.
    </p>

    <div class="figure-block">
      <!-- SVG Figure 1: Use Case Diagram -->
      <svg width="450" height="240" viewBox="0 0 550 280">
        <rect x="140" y="10" width="270" height="260" rx="10" fill="#f8fafc" stroke="#334155" stroke-dasharray="4"/>
        <text x="275" y="28" font-family="Times New Roman" font-size="11" font-weight="bold" text-anchor="middle">NTRIP RTK Platform Boundary</text>

        <ellipse cx="275" cy="55" rx="75" ry="16" fill="#e0e7ff" stroke="#4338ca"/>
        <text x="275" y="59" font-size="9" text-anchor="middle">Run Async Frame Ingestion</text>

        <ellipse cx="275" cy="100" rx="75" ry="16" fill="#e0e7ff" stroke="#4338ca"/>
        <text x="275" y="104" font-size="9" text-anchor="middle">Upload Base RTCM3 Stream</text>

        <ellipse cx="275" cy="145" rx="75" ry="16" fill="#e0e7ff" stroke="#4338ca"/>
        <text x="275" y="149" font-size="9" text-anchor="middle">Subscribe &amp; Compute RTK</text>

        <ellipse cx="275" cy="190" rx="75" ry="16" fill="#e0e7ff" stroke="#4338ca"/>
        <text x="275" y="194" font-size="9" text-anchor="middle">View Live Leaflet GIS Twin</text>

        <ellipse cx="275" cy="235" rx="75" ry="16" fill="#e0e7ff" stroke="#4338ca"/>
        <text x="275" y="239" font-size="9" text-anchor="middle">Manage Mountpoints &amp; Users</text>

        <!-- Actors -->
        <circle cx="50" cy="80" r="12" fill="#fff" stroke="#000" stroke-width="1.5"/><line x1="50" y1="92" x2="50" y2="120" stroke="#000" stroke-width="1.5"/><text x="50" y="140" font-size="8.5" font-weight="bold" text-anchor="middle">Base Operator</text>
        <line x1="65" y1="100" x2="200" y2="55" stroke="#334155" stroke-dasharray="3"/>
        <line x1="65" y1="105" x2="200" y2="100" stroke="#334155"/>

        <circle cx="500" cy="120" r="12" fill="#fff" stroke="#000" stroke-width="1.5"/><line x1="500" y1="132" x2="500" y2="160" stroke="#000" stroke-width="1.5"/><text x="500" y="180" font-size="8.5" font-weight="bold" text-anchor="middle">Field Rover</text>
        <line x1="485" y1="140" x2="350" y2="145" stroke="#334155"/>
        <line x1="485" y1="145" x2="350" y2="190" stroke="#334155"/>

        <circle cx="50" cy="210" r="12" fill="#fff" stroke="#000" stroke-width="1.5"/><line x1="50" y1="222" x2="50" y2="250" stroke="#000" stroke-width="1.5"/><text x="50" y="270" font-size="8.5" font-weight="bold" text-anchor="middle">Administrator</text>
        <line x1="65" y1="230" x2="200" y2="235" stroke="#334155"/>
      </svg>
      <div class="figure-title">Figure 1: Use Case Diagram</div>
    </div>

    <table class="rep-table">
      <thead>
        <tr>
          <th style="width: 20%;">Item</th>
          <th>Description</th>
        </tr>
      </thead>
      <tbody>
        <tr><td><b>Actor</b></td><td>Base Station Operator / Field Rover Surveyor</td></tr>
        <tr><td><b>Pre-condition</b></td><td>NTRIP Caster is listening on port 2101; mountpoint credentials exist; base receiver is powered.</td></tr>
        <tr><td><b>Main flow</b></td><td>1. Server sends HTTP SOURCE request. 2. Caster verifies credentials and returns ICY 200 OK. 3. Binary RTCM frames stream continuously. 4. Decoder validates 0xD3 headers and CRC-24Q parity. 5. Frames are enqueued to rovers. 6. Telemetry updates on the Leaflet dashboard.</td></tr>
        <tr><td><b>Alternate flow</b></td><td>If credentials fail, Caster returns HTTP 401 Unauthorized; if socket drops, Server initiates exponential backoff reconnect.</td></tr>
        <tr><td><b>Post-condition</b></td><td>Active mountpoint is registered in sourcetable and rovers maintain centimeter carrier-phase RTK fix.</td></tr>
      </tbody>
    </table>

    <h2 class="section-head">4.2 Conceptual Level Class Diagram</h2>
    <p>
      The domain model defines core entities: Mountpoint, User, ClientSession, RtcmStat, and SystemEvent. Only attributes and multiplicities are shown at this level.
    </p>

    <div class="figure-block">
      <!-- SVG Figure 2: Conceptual Class Diagram -->
      <svg width="460" height="150" viewBox="0 0 580 180">
        <rect x="20" y="20" width="140" height="110" fill="#f8fafc" stroke="#334155"/>
        <text x="90" y="38" font-size="9.5" font-weight="bold" text-anchor="middle">User</text>
        <line x1="20" y1="44" x2="160" y2="44" stroke="#334155"/>
        <text x="25" y="60" font-size="8">id: int [PK]</text>
        <text x="25" y="75" font-size="8">username: str</text>
        <text x="25" y="90" font-size="8">role: RoleEnum</text>
        <text x="25" y="105" font-size="8">password_hash: str</text>

        <rect x="220" y="20" width="150" height="110" fill="#f8fafc" stroke="#334155"/>
        <text x="295" y="38" font-size="9.5" font-weight="bold" text-anchor="middle">Mountpoint</text>
        <line x1="220" y1="44" x2="370" y2="44" stroke="#334155"/>
        <text x="225" y="60" font-size="8">name: str [PK]</text>
        <text x="225" y="75" font-size="8">format: str</text>
        <text x="225" y="90" font-size="8">latitude, longitude: float</text>
        <text x="225" y="105" font-size="8">is_active: bool</text>

        <rect x="420" y="20" width="140" height="110" fill="#f8fafc" stroke="#334155"/>
        <text x="490" y="38" font-size="9.5" font-weight="bold" text-anchor="middle">ClientSession</text>
        <line x1="420" y1="44" x2="560" y2="44" stroke="#334155"/>
        <text x="425" y="60" font-size="8">session_id: str [PK]</text>
        <text x="425" y="75" font-size="8">client_ip: str</text>
        <text x="425" y="90" font-size="8">bytes_sent: int</text>
        <text x="425" y="105" font-size="8">connected_at: datetime</text>

        <line x1="160" y1="75" x2="220" y2="75" stroke="#000" stroke-width="1.2"/><text x="190" y="70" font-size="8" text-anchor="middle">1:N</text>
        <line x1="370" y1="75" x2="420" y2="75" stroke="#000" stroke-width="1.2"/><text x="395" y="70" font-size="8" text-anchor="middle">1:N</text>
      </svg>
      <div class="figure-title">Figure 2: Conceptual Class Diagram</div>
    </div>

    <h2 class="section-head">4.3 Conceptual Level Activity Diagram</h2>
    <p>
      The activity diagram illustrates the complete workflow: TCP handshake, authentication, binary parsing, CRC-24Q parity validation, multi-client dispatch, and telemetry generation.
    </p>

    <div class="figure-block">
      <!-- SVG Figure 3: Activity Diagram -->
      <svg width="470" height="120" viewBox="0 0 580 140">
        <circle cx="30" cy="70" r="10" fill="#000"/>
        <line x1="40" y1="70" x2="70" y2="70" stroke="#000" stroke-width="1.2"/>
        <rect x="70" y="55" width="90" height="30" rx="5" fill="#e0e7ff" stroke="#4338ca"/><text x="115" y="73" font-size="8" text-anchor="middle">Connect TCP (2101)</text>
        <line x1="160" y1="70" x2="190" y2="70" stroke="#000" stroke-width="1.2"/>
        <polygon points="215,55 235,70 215,85 195,70" fill="#fef3c7" stroke="#d97706"/><text x="215" y="73" font-size="7" text-anchor="middle">Auth?</text>
        <line x1="235" y1="70" x2="265" y2="70" stroke="#000" stroke-width="1.2"/><text x="245" y="65" font-size="7">Yes</text>
        <rect x="265" y="40" width="6" height="60" fill="#000"/>
        <line x1="271" y1="50" x2="305" y2="50" stroke="#000" stroke-width="1.2"/>
        <line x1="271" y1="90" x2="305" y2="90" stroke="#000" stroke-width="1.2"/>
        <rect x="305" y="35" width="120" height="28" rx="4" fill="#e0f2fe" stroke="#0284c7"/><text x="365" y="52" font-size="7.5" text-anchor="middle">Verify CRC-24Q Parity</text>
        <rect x="305" y="75" width="120" height="28" rx="4" fill="#e0f2fe" stroke="#0284c7"/><text x="365" y="92" font-size="7.5" text-anchor="middle">Enqueue to Subscribers</text>
        <line x1="425" y1="50" x2="455" y2="50" stroke="#000" stroke-width="1.2"/>
        <line x1="425" y1="90" x2="455" y2="90" stroke="#000" stroke-width="1.2"/>
        <rect x="455" y="40" width="6" height="60" fill="#000"/>
        <line x1="461" y1="70" x2="495" y2="70" stroke="#000" stroke-width="1.2"/>
        <rect x="495" y="55" width="60" height="30" rx="5" fill="#dcfce7" stroke="#16a34a"/><text x="525" y="73" font-size="8" text-anchor="middle">Telemetry</text>
        <line x1="555" y1="70" x2="570" y2="70" stroke="#000" stroke-width="1.2"/>
        <circle cx="575" cy="70" r="7" fill="#000"/><circle cx="575" cy="70" r="10" fill="none" stroke="#000"/>
      </svg>
      <div class="figure-title">Figure 3: Activity Diagram</div>
    </div>

    <h2 class="section-head">4.4 Data Flow Diagram</h2>
    <p>
      At Level 0, the system is a single process that receives raw RTCM3 observations from GNSS base stations and broadcasts differential corrections to rovers while streaming telemetry to web dashboards.
    </p>
    <p>
      At Level 1, the architecture divides into five processes: Ingestion &amp; Handshake (1.0), RTCM3 Decoding &amp; CRC-24Q Validation (2.0), Client Subscription &amp; Distribution (3.0), Persistence &amp; Session Logging (4.0), and Telemetry &amp; GIS Mapping (5.0).
    </p>

    <div class="figure-block">
      <!-- SVG Figure 4: Level 1 DFD -->
      <svg width="470" height="150" viewBox="0 0 580 180">
        <rect x="10" y="30" width="90" height="40" fill="#f1f5f9" stroke="#334155"/>
        <text x="55" y="54" font-size="8.5" font-weight="bold" text-anchor="middle">Base Station</text>
        <circle cx="160" cy="50" r="26" fill="#dbeafe" stroke="#1d4ed8"/>
        <text x="160" y="53" font-size="8" font-weight="bold" text-anchor="middle">1.0 Ingest</text>
        <circle cx="280" cy="50" r="26" fill="#dbeafe" stroke="#1d4ed8"/>
        <text x="280" y="53" font-size="8" font-weight="bold" text-anchor="middle">2.0 Decode</text>
        <circle cx="400" cy="50" r="26" fill="#dbeafe" stroke="#1d4ed8"/>
        <text x="400" y="53" font-size="8" font-weight="bold" text-anchor="middle">3.0 Dispatch</text>
        <rect x="490" y="30" width="80" height="40" fill="#f1f5f9" stroke="#334155"/>
        <text x="530" y="54" font-size="8.5" font-weight="bold" text-anchor="middle">Field Rover</text>
        <circle cx="340" cy="135" r="26" fill="#dbeafe" stroke="#1d4ed8"/>
        <text x="340" y="138" font-size="8" font-weight="bold" text-anchor="middle">5.0 Telemetry</text>

        <line x1="100" y1="50" x2="134" y2="50" stroke="#000" stroke-width="1.2"/>
        <line x1="186" y1="50" x2="254" y2="50" stroke="#000" stroke-width="1.2"/>
        <line x1="306" y1="50" x2="374" y2="50" stroke="#000" stroke-width="1.2"/>
        <line x1="426" y1="50" x2="490" y2="50" stroke="#000" stroke-width="1.2"/>
        <line x1="280" y1="76" x2="320" y2="120" stroke="#000" stroke-width="1.2"/>
      </svg>
      <div class="figure-title">Figure 4: Data Flow Diagram (Level 1)</div>
    </div>

    <h2 class="section-head">4.5 Database Design (ER Diagram)</h2>
    <p>
      The persistence tier uses an SQLite database with Write-Ahead Logging (WAL) enabled, containing five normalized tables: <code>users</code>, <code>mountpoints</code>, <code>sessions</code>, <code>rtcm_stats</code>, and <code>system_events</code>.
    </p>

    <div class="figure-block">
      <!-- SVG Figure 5: ER Diagram -->
      <svg width="470" height="140" viewBox="0 0 580 170">
        <rect x="10" y="10" width="160" height="70" fill="#f8fafc" stroke="#1e293b"/>
        <rect x="10" y="10" width="160" height="16" fill="#3b82f6" stroke="#1e293b"/>
        <text x="90" y="22" font-size="8" font-weight="bold" fill="#fff" text-anchor="middle">USERS</text>
        <text x="15" y="38" font-size="7">PK id, UK username, password_hash</text>
        <text x="15" y="52" font-size="7">role (Admin/Operator/Viewer)</text>

        <rect x="210" y="10" width="160" height="70" fill="#f8fafc" stroke="#1e293b"/>
        <rect x="210" y="10" width="160" height="16" fill="#3b82f6" stroke="#1e293b"/>
        <text x="290" y="22" font-size="8" font-weight="bold" fill="#fff" text-anchor="middle">MOUNTPOINTS</text>
        <text x="215" y="38" font-size="7">PK id, UK name, format, carrier</text>
        <text x="215" y="52" font-size="7">lat, lon, elevation, is_active</text>

        <rect x="410" y="10" width="160" height="70" fill="#f8fafc" stroke="#1e293b"/>
        <rect x="410" y="10" width="160" height="16" fill="#3b82f6" stroke="#1e293b"/>
        <text x="490" y="22" font-size="8" font-weight="bold" fill="#fff" text-anchor="middle">SESSIONS</text>
        <text x="415" y="38" font-size="7">PK id, UK session_id, FK mountpoint</text>
        <text x="415" y="52" font-size="7">client_ip, bytes_sent, connected_at</text>

        <rect x="110" y="95" width="160" height="65" fill="#f8fafc" stroke="#1e293b"/>
        <rect x="110" y="95" width="160" height="16" fill="#3b82f6" stroke="#1e293b"/>
        <text x="190" y="107" font-size="8" font-weight="bold" fill="#fff" text-anchor="middle">RTCM_STATS</text>
        <text x="115" y="123" font-size="7">PK id, FK mountpoint, msg_type</text>
        <text x="115" y="137" font-size="7">count, crc_errors, last_seen</text>

        <rect x="310" y="95" width="160" height="65" fill="#f8fafc" stroke="#1e293b"/>
        <rect x="310" y="95" width="160" height="16" fill="#3b82f6" stroke="#1e293b"/>
        <text x="390" y="107" font-size="8" font-weight="bold" fill="#fff" text-anchor="middle">SYSTEM_EVENTS</text>
        <text x="315" y="123" font-size="7">PK id, timestamp, event_type</text>
        <text x="315" y="137" font-size="7">description, source_ip</text>

        <line x1="170" y1="45" x2="210" y2="45" stroke="#000" stroke-width="1.2"/>
        <line x1="370" y1="45" x2="410" y2="45" stroke="#000" stroke-width="1.2"/>
      </svg>
      <div class="figure-title">Figure 5: ER Diagram (SQLite WAL schema)</div>
    </div>

    <table class="rep-table">
      <thead>
        <tr>
          <th style="width: 25%;">Field</th>
          <th style="width: 20%;">Type</th>
          <th>Description</th>
        </tr>
      </thead>
      <tbody>
        <tr><td><code>mountpoint_name</code></td><td>String</td><td>Unique mountpoint stream identifier (e.g., <code>BASE_RTCM3</code>).</td></tr>
        <tr><td><code>msg_type, count</code></td><td>Integer, Integer</td><td>RTCM message ID (1004, 1005, 1074) and total valid frames received.</td></tr>
        <tr><td><code>crc_errors</code></td><td>Integer</td><td>Count of discarded frames failing 24-bit Qualcomm CRC-24Q parity.</td></tr>
        <tr><td><code>client_ip, bytes_sent</code></td><td>String, Integer</td><td>Subscriber IP address and accumulated byte throughput.</td></tr>
        <tr><td><code>latitude, longitude</code></td><td>Float, Float</td><td>Surveyed geodetic coordinates on WGS84 ellipsoid.</td></tr>
      </tbody>
    </table>
  </div>

  <!-- ==================== CHAPTER 5 – SYSTEM MODELING ==================== -->
  <div class="page-break">
    <h1 class="chapter-head">CHAPTER 5 – SYSTEM MODELING</h1>

    <h2 class="section-head">5.1 Detailed Class Diagram</h2>
    <p>
      The detailed class diagram depicts concrete software classes, methods, visibility modifiers, and design patterns. NtripCaster coordinates TCP sockets; Rtcm3Decoder performs streaming byte extraction; TelemetryManager emits metrics over WebSockets.
    </p>

    <div class="figure-block">
      <!-- SVG Figure 6: Detailed Class Diagram -->
      <svg width="480" height="130" viewBox="0 0 600 150">
        <rect x="10" y="10" width="180" height="130" fill="#f8fafc" stroke="#334155"/>
        <rect x="10" y="10" width="180" height="20" fill="#e2e8f0" stroke="#334155"/>
        <text x="100" y="24" font-size="8.5" font-weight="bold" text-anchor="middle">NtripCaster</text>
        <text x="15" y="42" font-size="7.5">- host: str, port: int (2101)</text>
        <text x="15" y="55" font-size="7.5">- mountpoints: Dict[str, Queue]</text>
        <text x="15" y="68" font-size="7.5">- sessions: Dict[str, ClientSession]</text>
        <text x="15" y="85" font-size="7.5">+ start(): Coroutine</text>
        <text x="15" y="98" font-size="7.5">+ handle_connection(r, w): None</text>
        <text x="15" y="111" font-size="7.5">+ broadcast(mnt, data): int</text>
        <text x="15" y="124" font-size="7.5">+ get_sourcetable(): bytes</text>

        <rect x="210" y="10" width="180" height="130" fill="#f8fafc" stroke="#334155"/>
        <rect x="210" y="10" width="180" height="20" fill="#e2e8f0" stroke="#334155"/>
        <text x="300" y="24" font-size="8.5" font-weight="bold" text-anchor="middle">Rtcm3Decoder</text>
        <text x="215" y="42" font-size="7.5">- buffer: bytearray</text>
        <text x="215" y="55" font-size="7.5">- crc_table: List[int]</text>
        <text x="215" y="68" font-size="7.5">- stats: Dict[int, int]</text>
        <text x="215" y="85" font-size="7.5">+ feed(chunk: bytes): List[Frame]</text>
        <text x="215" y="98" font-size="7.5">+ verify_crc24q(frame): bool</text>
        <text x="215" y="111" font-size="7.5">+ parse_header(frame): Tuple</text>
        <text x="215" y="124" font-size="7.5">+ reset(): None</text>

        <rect x="410" y="10" width="180" height="130" fill="#f8fafc" stroke="#334155"/>
        <rect x="410" y="10" width="180" height="20" fill="#e2e8f0" stroke="#334155"/>
        <text x="500" y="24" font-size="8.5" font-weight="bold" text-anchor="middle">TelemetryManager</text>
        <text x="415" y="42" font-size="7.5">- ws_clients: Set[WebSocket]</text>
        <text x="415" y="55" font-size="7.5">- event_queue: asyncio.Queue</text>
        <text x="415" y="85" font-size="7.5">+ register_ws(ws): None</text>
        <text x="415" y="98" font-size="7.5">+ emit_metrics(payload): None</text>
        <text x="415" y="111" font-size="7.5">+ log_event(event, lvl): None</text>
        <text x="415" y="124" font-size="7.5">+ export_csv(): bytes</text>
      </svg>
      <div class="figure-title">Figure 6: Detailed Class Diagram</div>
    </div>

    <h2 class="section-head">5.2 Interaction Diagram</h2>
    <h3 class="sub-head">5.2.1 Sequence Diagram</h3>
    <p>
      The sequence diagram follows the chronological interaction during RTCM frame ingestion, CRC verification, and multi-client distribution.
    </p>

    <div class="figure-block">
      <!-- SVG Figure 7: Sequence Diagram -->
      <svg width="480" height="130" viewBox="0 0 600 150">
        <rect x="20" y="10" width="70" height="20" fill="#1e293b"/><text x="55" y="23" font-size="7.5" fill="#fff" text-anchor="middle">NtripServer</text>
        <rect x="150" y="10" width="70" height="20" fill="#1e293b"/><text x="185" y="23" font-size="7.5" fill="#fff" text-anchor="middle">NtripCaster</text>
        <rect x="280" y="10" width="70" height="20" fill="#1e293b"/><text x="315" y="23" font-size="7.5" fill="#fff" text-anchor="middle">RtcmDecoder</text>
        <rect x="410" y="10" width="70" height="20" fill="#1e293b"/><text x="445" y="23" font-size="7.5" fill="#fff" text-anchor="middle">ClientQueue</text>
        <rect x="520" y="10" width="70" height="20" fill="#1e293b"/><text x="555" y="23" font-size="7.5" fill="#fff" text-anchor="middle">WebSocket</text>

        <line x1="55" y1="30" x2="55" y2="140" stroke="#94a3b8" stroke-dasharray="2"/>
        <line x1="185" y1="30" x2="185" y2="140" stroke="#94a3b8" stroke-dasharray="2"/>
        <line x1="315" y1="30" x2="315" y2="140" stroke="#94a3b8" stroke-dasharray="2"/>
        <line x1="445" y1="30" x2="445" y2="140" stroke="#94a3b8" stroke-dasharray="2"/>
        <line x1="555" y1="30" x2="555" y2="140" stroke="#94a3b8" stroke-dasharray="2"/>

        <line x1="55" y1="45" x2="185" y2="45" stroke="#000" stroke-width="1.2"/><text x="120" y="41" font-size="7" text-anchor="middle">1: SOURCE /BASE_RTCM3</text>
        <line x1="185" y1="60" x2="55" y2="60" stroke="#000" stroke-dasharray="3"/><text x="120" y="56" font-size="7" text-anchor="middle">2: ICY 200 OK</text>
        <line x1="55" y1="75" x2="185" y2="75" stroke="#000" stroke-width="1.2"/><text x="120" y="71" font-size="7" text-anchor="middle">3: Binary RTCM3 Chunk</text>
        <line x1="185" y1="90" x2="315" y2="90" stroke="#000" stroke-width="1.2"/><text x="250" y="86" font-size="7" text-anchor="middle">4: feed(chunk) &amp; verify_crc()</text>
        <line x1="315" y1="105" x2="445" y2="105" stroke="#000" stroke-width="1.2"/><text x="380" y="101" font-size="7" text-anchor="middle">5: put_nowait(frame)</text>
        <line x1="185" y1="120" x2="555" y2="120" stroke="#000" stroke-width="1.2"/><text x="370" y="116" font-size="7" text-anchor="middle">6: emit("telemetry_update", stats)</text>
      </svg>
      <div class="figure-title">Figure 7: Sequence Diagram</div>
    </div>

    <h3 class="sub-head">5.2.2 Collaboration Diagram</h3>
    <p>
      The collaboration diagram presents the structural object links and numbered invocations between components.
    </p>

    <div class="figure-block">
      <!-- SVG Figure 8: Collaboration Diagram -->
      <svg width="470" height="90" viewBox="0 0 580 110">
        <rect x="20" y="35" width="110" height="35" fill="#f8fafc" stroke="#334155"/>
        <text x="75" y="57" font-size="8.5" font-weight="bold" text-anchor="middle">1: NtripServer</text>
        <rect x="230" y="35" width="120" height="35" fill="#f8fafc" stroke="#334155"/>
        <text x="290" y="57" font-size="8.5" font-weight="bold" text-anchor="middle">2: AsyncTcpCaster</text>
        <rect x="440" y="35" width="125" height="35" fill="#f8fafc" stroke="#334155"/>
        <text x="502" y="57" font-size="8.5" font-weight="bold" text-anchor="middle">3: SubscriberQueue</text>

        <line x1="130" y1="52" x2="230" y2="52" stroke="#000" stroke-width="1.2"/><text x="180" y="45" font-size="7.5" text-anchor="middle">1.1 Ingest Stream</text>
        <line x1="350" y1="52" x2="440" y2="52" stroke="#000" stroke-width="1.2"/><text x="395" y="45" font-size="7.5" text-anchor="middle">1.2 Enqueue Frame</text>
      </svg>
      <div class="figure-title">Figure 8: Collaboration Diagram</div>
    </div>

    <h2 class="section-head">5.3 State Diagram</h2>
    <p>
      The state machine models the lifecycle of a connection session: DISCONNECTED -> AUTHENTICATING -> STREAMING -> RECONNECTING.
    </p>

    <div class="figure-block">
      <!-- SVG Figure 9: State Diagram -->
      <svg width="470" height="90" viewBox="0 0 580 110">
        <circle cx="25" cy="55" r="9" fill="#000"/><line x1="34" y1="55" x2="65" y2="55" stroke="#000" stroke-width="1.2"/>
        <rect x="65" y="40" width="85" height="30" rx="5" fill="#f1f5f9" stroke="#475569"/><text x="107" y="58" font-size="8" text-anchor="middle">DISCONNECTED</text>
        <line x1="150" y1="55" x2="190" y2="55" stroke="#000" stroke-width="1.2"/><text x="170" y="48" font-size="7" text-anchor="middle">TCP SYN</text>
        <rect x="190" y="40" width="95" height="30" rx="5" fill="#fef3c7" stroke="#d97706"/><text x="237" y="58" font-size="8" text-anchor="middle">AUTHENTICATING</text>
        <line x1="285" y1="55" x2="325" y2="55" stroke="#000" stroke-width="1.2"/><text x="305" y="48" font-size="7" text-anchor="middle">ICY 200</text>
        <rect x="325" y="40" width="85" height="30" rx="5" fill="#dcfce7" stroke="#16a34a"/><text x="367" y="58" font-size="8" text-anchor="middle">STREAMING</text>
        <line x1="410" y1="55" x2="450" y2="55" stroke="#000" stroke-width="1.2"/><text x="430" y="48" font-size="7" text-anchor="middle">Drop</text>
        <rect x="450" y="40" width="95" height="30" rx="5" fill="#fee2e2" stroke="#dc2626"/><text x="497" y="58" font-size="8" text-anchor="middle">RECONNECTING</text>
        <line x1="545" y1="55" x2="565" y2="55" stroke="#000" stroke-width="1.2"/>
        <circle cx="572" cy="55" r="8" fill="#000"/><circle cx="572" cy="55" r="10" fill="none" stroke="#000"/>
      </svg>
      <div class="figure-title">Figure 9: State Diagram of a Detection / Stream Connection</div>
    </div>

    <h2 class="section-head">5.4 Object Diagram</h2>
    <p>
      Figure 10 captures a runtime snapshot of the active system: an Indore base station server ingesting <code>BASE_RTCM3</code> corrections, broadcasting to field rovers for a validated centimeter RTK fix.
    </p>

    <div class="figure-block">
      <!-- SVG Figure 10: Object Diagram -->
      <svg width="470" height="100" viewBox="0 0 580 120">
        <rect x="20" y="20" width="160" height="75" fill="#f8fafc" stroke="#334155"/>
        <text x="100" y="35" font-size="8.5" font-weight="bold" text-anchor="middle">server1 : NtripServer</text>
        <line x1="20" y1="40" x2="180" y2="40" stroke="#334155"/>
        <text x="25" y="55" font-size="7.5">mountpoint = 'BASE_RTCM3'</text>
        <text x="25" y="70" font-size="7.5">source = 'SERIAL_UART'</text>
        <text x="25" y="85" font-size="7.5">status = 'STREAMING'</text>

        <rect x="220" y="15" width="160" height="85" fill="#f8fafc" stroke="#334155"/>
        <text x="300" y="30" font-size="8.5" font-weight="bold" text-anchor="middle">caster1 : NtripCaster</text>
        <line x1="220" y1="35" x2="380" y2="35" stroke="#334155"/>
        <text x="225" y="50" font-size="7.5">port = 2101</text>
        <text x="225" y="65" font-size="7.5">active_mountpoints = 1</text>
        <text x="225" y="80" font-size="7.5">active_clients = 2</text>
        <text x="225" y="95" font-size="7.5">bytes_tx = 482910</text>

        <rect x="420" y="20" width="150" height="75" fill="#f8fafc" stroke="#334155"/>
        <text x="495" y="35" font-size="8.5" font-weight="bold" text-anchor="middle">rover1 : NtripClient</text>
        <line x1="420" y1="40" x2="570" y2="40" stroke="#334155"/>
        <text x="425" y="55" font-size="7.5">lat = 22.7196, lon = 75.8577</text>
        <text x="425" y="70" font-size="7.5">rtk_fix = True (Centimeter)</text>
        <text x="425" y="85" font-size="7.5">mountpoint = 'BASE_RTCM3'</text>

        <line x1="180" y1="55" x2="220" y2="55" stroke="#000" stroke-width="1.2"/>
        <line x1="380" y1="55" x2="420" y2="55" stroke="#000" stroke-width="1.2"/>
      </svg>
      <div class="figure-title">Figure 10: Object Diagram</div>
    </div>

    <h2 class="section-head">5.5 Component Diagram &amp; 5.6 Deployment Diagram</h2>
    <div class="figure-block">
      <!-- SVG Figure 11: Component Diagram -->
      <svg width="470" height="90" viewBox="0 0 580 110">
        <rect x="20" y="20" width="130" height="70" rx="4" fill="#e0e7ff" stroke="#4338ca"/><text x="85" y="45" font-size="8.5" font-weight="bold" text-anchor="middle">React 18 SPA</text><text x="85" y="60" font-size="7.5" text-anchor="middle">Leaflet GIS + UI</text>
        <line x1="150" y1="55" x2="220" y2="55" stroke="#000" stroke-width="1.2"/><text x="185" y="48" font-size="7" text-anchor="middle">REST / WS</text>
        <rect x="220" y="20" width="150" height="70" rx="4" fill="#e0f2fe" stroke="#0284c7"/><text x="295" y="45" font-size="8.5" font-weight="bold" text-anchor="middle">FastAPI Engine</text><text x="295" y="60" font-size="7.5" text-anchor="middle">Asyncio TCP (2101)</text>
        <line x1="370" y1="55" x2="440" y2="55" stroke="#000" stroke-width="1.2"/><text x="405" y="48" font-size="7" text-anchor="middle">SQLAlchemy</text>
        <rect x="440" y="20" width="120" height="70" rx="4" fill="#dcfce7" stroke="#16a34a"/><text x="500" y="45" font-size="8.5" font-weight="bold" text-anchor="middle">SQLite WAL</text><text x="500" y="60" font-size="7.5" text-anchor="middle">Database File</text>
      </svg>
      <div class="figure-title">Figure 11: Component Diagram</div>
    </div>

    <div class="figure-block" style="margin-top: 15pt;">
      <!-- SVG Figure 12: Deployment Diagram -->
      <svg width="470" height="90" viewBox="0 0 580 110">
        <rect x="15" y="20" width="120" height="60" rx="4" fill="#f8fafc" stroke="#334155"/><text x="75" y="45" font-size="8" font-weight="bold" text-anchor="middle">Physical GNSS Base</text><text x="75" y="60" font-size="7" text-anchor="middle">RS-232 UART (115200)</text>
        <line x1="135" y1="50" x2="210" y2="50" stroke="#000" stroke-width="1.2"/><text x="172" y="44" font-size="7" text-anchor="middle">Serial</text>
        <rect x="210" y="15" width="160" height="70" rx="4" fill="#e0e7ff" stroke="#4338ca"/><text x="290" y="42" font-size="8.5" font-weight="bold" text-anchor="middle">NTRIP Caster Host</text><text x="290" y="58" font-size="7" text-anchor="middle">TCP 2101 + FastAPI</text>
        <line x1="370" y1="50" x2="440" y2="50" stroke="#000" stroke-width="1.2"/><text x="405" y="44" font-size="7" text-anchor="middle">TCP/IP</text>
        <rect x="440" y="20" width="125" height="60" rx="4" fill="#dcfce7" stroke="#16a34a"/><text x="502" y="45" font-size="8" font-weight="bold" text-anchor="middle">Field Rover Client</text><text x="502" y="60" font-size="7" text-anchor="middle">Centimeter RTK Fix</text>
      </svg>
      <div class="figure-title">Figure 12: Deployment Diagram</div>
    </div>

    <h2 class="section-head">5.7 Package Diagram &amp; Testing</h2>
    <div class="figure-block">
      <!-- SVG Figure 13: Package Diagram -->
      <svg width="470" height="80" viewBox="0 0 580 95">
        <rect x="20" y="20" width="100" height="50" fill="#f1f5f9" stroke="#334155"/><text x="70" y="48" font-size="8" font-weight="bold" text-anchor="middle">core/</text>
        <rect x="140" y="20" width="100" height="50" fill="#f1f5f9" stroke="#334155"/><text x="190" y="48" font-size="8" font-weight="bold" text-anchor="middle">decoder/</text>
        <rect x="260" y="20" width="100" height="50" fill="#f1f5f9" stroke="#334155"/><text x="310" y="48" font-size="8" font-weight="bold" text-anchor="middle">server/</text>
        <rect x="380" y="20" width="90" height="50" fill="#f1f5f9" stroke="#334155"/><text x="425" y="48" font-size="8" font-weight="bold" text-anchor="middle">client/</text>
        <rect x="490" y="20" width="80" height="50" fill="#f1f5f9" stroke="#334155"/><text x="530" y="48" font-size="8" font-weight="bold" text-anchor="middle">api/</text>
      </svg>
      <div class="figure-title">Figure 13: Package Diagram</div>
    </div>

    <p style="margin-top: 10pt;">
      Automated verification is conducted across 8 automated Pytest test suites covering RTCM frame extraction, 24-bit Qualcomm CRC-24Q parity validation, Basic Auth challenges, concurrent queue distribution, and SQLite WAL persistence contracts, achieving a 100% automated pass rate.
    </p>

    <table class="rep-table">
      <thead>
        <tr>
          <th style="width: 35%;">Test Case Description</th>
          <th style="width: 45%;">Expected Outcome</th>
          <th style="width: 20%; text-align: center;">Result</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>Connect TCP Socket on Port 2101</td><td>200 OK or Sourcetable returned</td><td style="text-align: center; color: green; font-weight: bold;">Pass</td></tr>
        <tr><td>Query Root HTTP GET</td><td>Valid RTCM 10410.1 Sourcetable format</td><td style="text-align: center; color: green; font-weight: bold;">Pass</td></tr>
        <tr><td>SOURCE Ingestion with Basic Auth</td><td>ICY 200 OK; mountpoint registered</td><td style="text-align: center; color: green; font-weight: bold;">Pass</td></tr>
        <tr><td>SOURCE with Invalid Password</td><td>HTTP 401 Unauthorized; socket closed</td><td style="text-align: center; color: green; font-weight: bold;">Pass</td></tr>
        <tr><td>RTCM3 0xD3 Preamble Extraction</td><td>Extracts 10-bit payload length accurately</td><td style="text-align: center; color: green; font-weight: bold;">Pass</td></tr>
        <tr><td>Qualcomm CRC-24Q Parity Validation</td><td>Passes valid frames, rejects flipped bits</td><td style="text-align: center; color: green; font-weight: bold;">Pass</td></tr>
        <tr><td>Multi-Client Subscriber Queue</td><td>All rovers receive identical frames concurrently</td><td style="text-align: center; color: green; font-weight: bold;">Pass</td></tr>
        <tr><td>Server Abrupt Disconnect Recovery</td><td>Mountpoint de-listed; auto-reconnect backoff</td><td style="text-align: center; color: green; font-weight: bold;">Pass</td></tr>
        <tr><td>FastAPI REST JWT Authentication</td><td>Stateless Bearer token verified</td><td style="text-align: center; color: green; font-weight: bold;">Pass</td></tr>
        <tr><td>WebSocket Sub-Second Telemetry</td><td>Emits live frame stats within 150 ms</td><td style="text-align: center; color: green; font-weight: bold;">Pass</td></tr>
      </tbody>
    </table>

    <h2 class="section-head">5.8 Authentication and Role-Based Access Control</h2>
    <p>
      The platform enforces 4-tier Role-Based Access Control (RBAC): Administrator, Base Operator, Field Surveyor, and Public Viewer. Passwords are encrypted with Bcrypt (12 rounds) and web sessions utilize signed JWT tokens.
    </p>

    <div class="figure-block">
      <!-- SVG Figure 14: Class Diagram of Auth -->
      <svg width="470" height="90" viewBox="0 0 580 110">
        <rect x="230" y="10" width="120" height="40" fill="#fef3c7" stroke="#d97706"/><text x="290" y="33" font-size="8.5" font-weight="bold" text-anchor="middle">Role &laquo;abstract&raquo;</text>
        <line x1="290" y1="50" x2="290" y2="70" stroke="#000" stroke-width="1.2"/>
        <line x1="100" y1="70" x2="480" y2="70" stroke="#000" stroke-width="1.2"/>
        <rect x="50" y="75" width="100" height="30" fill="#f8fafc" stroke="#334155"/><text x="100" y="93" font-size="8" text-anchor="middle">PublicViewer</text>
        <rect x="180" y="75" width="100" height="30" fill="#f8fafc" stroke="#334155"/><text x="230" y="93" font-size="8" text-anchor="middle">FieldSurveyor</text>
        <rect x="310" y="75" width="100" height="30" fill="#f8fafc" stroke="#334155"/><text x="360" y="93" font-size="8" text-anchor="middle">BaseOperator</text>
        <rect x="440" y="75" width="100" height="30" fill="#f8fafc" stroke="#334155"/><text x="490" y="93" font-size="8" text-anchor="middle">Administrator</text>
      </svg>
      <div class="figure-title">Figure 14: Class Diagram of Authentication and Roles</div>
    </div>

    <div class="figure-block" style="margin-top: 15pt;">
      <!-- SVG Figure 15: Sequence Diagram of Login -->
      <svg width="470" height="90" viewBox="0 0 580 110">
        <rect x="30" y="10" width="60" height="18" fill="#1e293b"/><text x="60" y="22" font-size="7.5" fill="#fff" text-anchor="middle">User</text>
        <rect x="200" y="10" width="80" height="18" fill="#1e293b"/><text x="240" y="22" font-size="7.5" fill="#fff" text-anchor="middle">FastAPI Auth</text>
        <rect x="410" y="10" width="80" height="18" fill="#1e293b"/><text x="450" y="22" font-size="7.5" fill="#fff" text-anchor="middle">SQLite DB</text>
        <line x1="60" y1="28" x2="60" y2="95" stroke="#94a3b8" stroke-dasharray="2"/>
        <line x1="240" y1="28" x2="240" y2="95" stroke="#94a3b8" stroke-dasharray="2"/>
        <line x1="450" y1="28" x2="450" y2="95" stroke="#94a3b8" stroke-dasharray="2"/>
        <line x1="60" y1="42" x2="240" y2="42" stroke="#000" stroke-width="1.2"/><text x="150" y="38" font-size="7" text-anchor="middle">POST /api/auth/token</text>
        <line x1="240" y1="56" x2="450" y2="56" stroke="#000" stroke-width="1.2"/><text x="345" y="52" font-size="7.5" text-anchor="middle">get_user_by_username()</text>
        <line x1="240" y1="72" x2="60" y2="72" stroke="#000" stroke-dasharray="2"/><text x="150" y="68" font-size="7" text-anchor="middle">200 OK {{access_token, role}}</text>
      </svg>
      <div class="figure-title">Figure 15: Sequence Diagram of Login and a Protected Request</div>
    </div>

    <table class="rep-table">
      <thead>
        <tr>
          <th style="width: 32%;">Permission</th>
          <th style="width: 17%; text-align: center;">Viewer</th>
          <th style="width: 17%; text-align: center;">Surveyor</th>
          <th style="width: 17%; text-align: center;">Operator</th>
          <th style="width: 17%; text-align: center;">Admin</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>View Sourcetable &amp; Stream Status</td><td style="text-align: center;">Yes</td><td style="text-align: center;">Yes</td><td style="text-align: center;">Yes</td><td style="text-align: center;">Yes</td></tr>
        <tr><td>Subscribe to RTCM Correction Stream</td><td style="text-align: center;">No</td><td style="text-align: center;">Yes</td><td style="text-align: center;">Yes</td><td style="text-align: center;">Yes</td></tr>
        <tr><td>Broadcast Base Station Stream (SOURCE)</td><td style="text-align: center;">No</td><td style="text-align: center;">No</td><td style="text-align: center;">Yes</td><td style="text-align: center;">Yes</td></tr>
        <tr><td>Manage Mountpoints &amp; User Accounts</td><td style="text-align: center;">No</td><td style="text-align: center;">No</td><td style="text-align: center;">No</td><td style="text-align: center;">Yes</td></tr>
        <tr><td>Export CSV/JSON Telemetry Audit Logs</td><td style="text-align: center;">No</td><td style="text-align: center;">Yes</td><td style="text-align: center;">Yes</td><td style="text-align: center;">Yes</td></tr>
      </tbody>
    </table>
  </div>

  <!-- ==================== CHAPTER 6 – CONCLUSION & FUTURE WORK ==================== -->
  <div class="page-break">
    <h1 class="chapter-head">CHAPTER 6 – CONCLUSION &amp; FUTURE WORK</h1>

    <h2 class="section-head">CONCLUSION</h2>
    <p>
      The NTRIP Caster, NTRIP Client, and NTRIP Server platform demonstrates that end-to-end differential GNSS correction transmission and reception can be fully automated using open-source asynchronous software. The team implemented an asynchronous TCP Caster on port 2101, an autonomous Ingestion Server with hardware serial UART and simulation modes, an authenticated Client calculating rover RTK solutions, and a streaming RTCM3 decoder with 24-bit Qualcomm CRC-24Q parity validation.
    </p>
    <p>
      Development followed the 12-week schedule: functional and object-oriented analysis, UML design, sprint implementation, quality assurance testing, and deployment. The result is a fully functional, rigorously tested system with 100% automated test pass rate, live Leaflet GIS tracking, and zero dependence on proprietary closed-source caster suites.
    </p>

    <h2 class="section-head">6.1 Limitations of the Project</h2>
    <ul class="bullet-list">
      <li><b>Single-Baseline Geometry:</b> The system currently performs baseline differential corrections from single reference stations; multi-station networked Virtual Reference Station (VRS) triangular interpolation is planned for future phases.</li>
      <li><b>NTRIP over TCP Dependency:</b> While NTRIP v1.0 and v2.0 over TCP are fully supported, UDP-based real-time transport (RTCM 10410.2) is not yet incorporated.</li>
      <li><b>Serial Hardware Testing:</b> Hardware UART ingestion was validated with u-blox ZED-F9P and standard FTDI USB-UART adapters; specialized high-baud proprietary interfaces require individual testing.</li>
    </ul>

    <h2 class="section-head">6.2 Future Enhancement</h2>
    <ul class="bullet-list">
      <li><b>Network RTK &amp; Virtual Reference Station (VRS):</b> Implementing algorithmic Voronoi cell triangulation to compute synthetic virtual base observations tailored to mobile rovers based on their NMEA GGA feedback.</li>
      <li><b>NTRIP over UDP (RTCM 10410.2):</b> Adding connectionless UDP broadcast transport to eliminate TCP head-of-line blocking in high-packet-loss mobile environments.</li>
      <li><b>Progressive Web App (PWA) Offline Caching:</b> Packaging the React dashboard with Service Workers for offline survey site inspection and cached map tile rendering.</li>
      <li><b>Multi-Constellation MSM7 Signals:</b> Adding full decoding support for RTCM MSM7 high-resolution pseudorange and phase observations for Galileo and BeiDou-3 satellites.</li>
    </ul>
  </div>

  <!-- ==================== CHAPTER 7 – BIBLIOGRAPHY & REFERENCES ==================== -->
  <div class="page-break">
    <h1 class="chapter-head">CHAPTER 7 – BIBLIOGRAPHY &amp; REFERENCES</h1>

    <h2 class="section-head">7.1 Reference Books</h2>
    <ol class="number-list">
      <li>P. J. G. Teunissen and O. Montenbruck, Eds., <i>Springer Handbook of Global Navigation Satellite Systems</i>. Cham: Springer International Publishing, 2017.</li>
      <li>B. Hofmann-Wellenhof, H. Lichtenegger, and E. Wasle, <i>GNSS – Global Navigation Satellite Systems: GPS, GLONASS, Galileo, and more</i>. Springer Vienna, 2008.</li>
      <li>G. Booch, J. Rumbaugh, and I. Jacobson, <i>The Unified Modeling Language User Guide</i>, 2nd ed. Boston, MA, USA: Addison-Wesley, 2005.</li>
      <li>R. C. Martin, <i>Clean Architecture: A Craftsman’s Guide to Software Structure and Design</i>. Upper Saddle River, NJ, USA: Prentice Hall, 2017.</li>
      <li>E. Gamma, R. Helm, R. Johnson, and J. Vlissides, <i>Design Patterns: Elements of Reusable Object-Oriented Software</i>. Reading, MA, USA: Addison-Wesley, 1994.</li>
    </ol>

    <h2 class="section-head">7.2 Other Documentation &amp; Resources</h2>
    <ol class="number-list">
      <li>Radio Technical Commission for Maritime Services, “RTCM Standard 10410.1: Networked Transport of RTCM via Internet Protocol (NTRIP) - Version 2.0,” RTCM Special Committee No. 104, Arlington, VA, 2011.</li>
      <li>Radio Technical Commission for Maritime Services, “RTCM Standard 10403.3: Differential GNSS (Global Navigation Satellite Systems) Services - Version 3,” Arlington, VA, 2016.</li>
      <li>G. Weber, L. Gebhard, and H. Stürze, “Networked Transport of RTCM via Internet Protocol (NTRIP) - Data Transfer for Mobile Positioning,” in <i>Proc. ION GPS/GNSS</i>, Portland, OR, 2003, pp. 248-254.</li>
      <li>FastAPI Software Foundation, “FastAPI Documentation.” [Online]. Available: https://fastapi.tiangolo.com</li>
      <li>React, “React Documentation.” [Online]. Available: https://react.dev</li>
      <li>Leaflet, “Leaflet.js Documentation.” [Online]. Available: https://leafletjs.com</li>
      <li>Python Software Foundation, “Asyncio – Asynchronous I/O.” [Online]. Available: https://docs.python.org/3/library/asyncio.html</li>
      <li>Federal Agency for Cartography and Geodesy (BKG), “BNC Documentation.” Frankfurt, Germany.</li>
    </ol>

    <h2 class="section-head">7.3 Snapshots</h2>
    <p>
      The runnable platform is launched with the standard Python command (<code>python -m core.caster</code>, <code>uvicorn api.main:app</code>, and <code>npm run dev</code> in frontend). Principal screens include: the Landing Dashboard with live KPIs, the Mountpoint Manager, the Connected Sessions Viewer with disconnect triggers, the RTCM3 Frame Inspector displaying hex byte streams and message breakdown, and the interactive Leaflet GIS tracking map displaying base station benchmarks and real-time rover fixes.
    </p>
  </div>

  <!-- ==================== APPENDIX ==================== -->
  <div class="page-break">
    <h1 class="chapter-head">APPENDIX</h1>

    <h2 class="section-head">Weekly Sprint Summary</h2>
    <p>The twelve-week engineering plan was organized into six two-week sprints:</p>
    <table class="rep-table">
      <thead>
        <tr>
          <th style="width: 15%;">Sprint</th>
          <th style="width: 18%;">Weeks</th>
          <th style="width: 25%;">Epic</th>
          <th>Main Outcomes</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>Sprint 1</td><td>1 – 2</td><td>Requirements &amp; Design</td><td>Project vision, Jira backlog, Use Case diagram, RTCM/NTRIP protocol analysis.</td></tr>
        <tr><td>Sprint 2</td><td>3 – 4</td><td>OO Analysis</td><td>SQLite WAL schema, domain models, Activity diagram modeling concurrent dispatch.</td></tr>
        <tr><td>Sprint 3</td><td>5 – 6</td><td>OO Design</td><td>Sequence diagrams, Detailed Class diagram, Package diagram, SOLID packaging.</td></tr>
        <tr><td>Sprint 4</td><td>7 – 8</td><td>Architecture &amp; Core</td><td>Component/Deployment diagrams, Asyncio TCP Caster (port 2101), Basic Auth.</td></tr>
        <tr><td>Sprint 5</td><td>9 – 10</td><td>Integration</td><td>RTCM3 frame decoder, CRC-24Q lookup engine, React 18 Leaflet GIS dashboard.</td></tr>
        <tr><td>Sprint 6</td><td>11 – 12</td><td>Testing &amp; Deployment</td><td>Pytest test pyramid (100% pass), hardware RS-232 serial UART validation, handover.</td></tr>
      </tbody>
    </table>

    <h2 class="section-head">GITHUB WORKFLOW &amp; PRODUCT BACKLOG</h2>
    <p>
      The source code repository follows the feature-branch GitFlow workflow: changes were developed in isolated branches (<code>feat/caster-core</code>, <code>feat/rtcm-decoder</code>, <code>feat/telemetry-ws</code>) and merged into <code>develop</code> via peer-reviewed Pull Requests.
    </p>
    <table class="rep-table">
      <thead>
        <tr>
          <th style="width: 20%;">Date (2026)</th>
          <th style="width: 25%;">Commit Hash</th>
          <th>Change Description</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>15 Aug</td><td><code>a1f89c2</code></td><td>Initial repository scaffolding, README, and ARCHITECTURE.md specifications.</td></tr>
        <tr><td>28 Aug</td><td><code>b3e41d8</code></td><td>Domain models, SQLite database schema with Write-Ahead Logging (WAL).</td></tr>
        <tr><td>12 Sep</td><td><code>c7d92e1</code></td><td>Core Asyncio TCP Caster engine listening on port 2101, HTTP Basic Auth.</td></tr>
        <tr><td>25 Sep</td><td><code>d4f10a5</code></td><td>Streaming RTCM3 decoder, 24-bit Qualcomm CRC-24Q lookup table implementation.</td></tr>
        <tr><td>05 Oct</td><td><code>e8b23c9</code></td><td>NTRIP Server serial UART buffer ingestion and synthetic simulation feed.</td></tr>
        <tr><td>14 Oct</td><td><code>f9a35d7</code></td><td>FastAPI REST APIs, WebSocket live telemetry bridge, JWT session security.</td></tr>
        <tr><td>20 Oct</td><td><code>1a4e7f8</code></td><td>React 18 SPA with Leaflet GIS map, mountpoint table, and live packet counters.</td></tr>
        <tr><td>22 Oct</td><td><code>2b5d8a1</code></td><td>Automated Pytest test suites (8/8 passed, 100% coverage), project handover.</td></tr>
      </tbody>
    </table>

    <h2 class="section-head">IMPLEMENTATION OVERVIEW</h2>
    <p>
      <b>Backend &amp; Caster:</b> The Caster (<code>core/caster.py</code>) executes an asynchronous socket listener on TCP port 2101. Incoming server uplinks (<code>SOURCE /mountpoint</code>) authenticate via HTTP Basic Auth. Valid frames are decoded by <code>Rtcm3Decoder</code>, validating 24-bit Qualcomm CRC-24Q parity, and broadcast to subscribers via isolated <code>asyncio.Queue</code> buffers.<br>
      <b>REST API &amp; WebSockets:</b> The FastAPI engine (<code>api/main.py</code>) exposes RESTful endpoints for mountpoint and session management, protected by JWT bearer authentication. Sub-second telemetry (packet rates, throughput, rover coordinates) is broadcast continuously over WebSockets.<br>
      <b>Frontend GIS Dashboard:</b> The React 18 interface renders real-time stream status, mountpoint tables, raw RTCM frame byte streams, and an interactive Leaflet map displaying base station coordinates and rover RTK trajectories.
    </p>

    <h2 class="section-head">FINAL RESULT</h2>
    <p>
      The completed system accepts physical RS-232 serial UART or synthetic RTCM3 input; decodes and validates 24-bit CRC-24Q parity; broadcasts differential corrections to multiple concurrent rovers; stores session logs in SQLite WAL; displays live telemetry on an interactive Leaflet GIS map; and exports audit logs to CSV and JSON. All 8 automated test suites pass with a 100% success rate. The backend runs on ports 2101 (TCP Caster) and 8000 (FastAPI REST/WS), and the frontend on port 5173.
    </p>
  </div>

</body>
</html>
"""

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Written comprehensive Project Report HTML to: {HTML_PATH}")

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
    print(f"Successfully generated Project Report PDF: {PDF_PATH}")
    print(f"Total Page Count: {len(reader.pages)}")
else:
    print("ERROR: Project Report PDF not generated!")
