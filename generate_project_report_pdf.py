"""
Script to generate exact 21-page Academic Project Report PDF
for the Major Project:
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

# We will construct a 21-page document where each page is an exact .page-box
# Each .page-box has height: 265mm; border: 1.5px solid #000; box-sizing: border-box; page-break-after: always;
html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Project Report - NTRIP RTK Correction Platform</title>
  <style>
    @page {{
      size: 210mm 297mm;
      margin: 14mm 16mm 14mm 16mm;
    }}

    * {{
      box-sizing: border-box;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}

    body {{
      font-family: 'Times New Roman', Times, serif;
      font-size: 10.5pt;
      line-height: 1.32;
      color: #000000;
      background: #ffffff;
      margin: 0;
      padding: 0;
      text-align: justify;
    }}

    .page-box {{
      width: 100%;
      height: 269mm;
      max-height: 269mm;
      page-break-after: always;
      break-after: page;
      border: 1.5px solid #000000;
      padding: 8mm 11mm;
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

    /* Institutional Header for preliminary pages */
    .prelim-header {{
      text-align: center;
      margin-bottom: 12pt;
    }}

    .prelim-header .inst-title {{
      font-size: 11pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 2pt 0;
    }}

    .prelim-header .dept-title {{
      font-size: 10pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0 0 2pt 0;
    }}

    .prelim-header .sub-title {{
      font-size: 9.5pt;
      font-weight: bold;
      text-transform: uppercase;
      margin: 0;
    }}

    /* Section Headings */
    h1.chapter-title {{
      font-size: 13pt;
      font-weight: bold;
      text-transform: uppercase;
      text-align: center;
      margin: 0 0 10pt 0;
      letter-spacing: 0.5px;
    }}

    h2.heading-2 {{
      font-size: 11pt;
      font-weight: bold;
      margin: 8pt 0 3pt 0;
      text-align: left;
    }}

    h3.heading-3 {{
      font-size: 10.5pt;
      font-weight: bold;
      margin: 6pt 0 2pt 0;
      text-align: left;
    }}

    p {{
      margin: 0 0 5pt 0;
      text-indent: 20pt;
      text-align: justify;
    }}

    ul.bullet-list {{
      margin: 2pt 0 6pt 0;
      padding-left: 18pt;
      list-style-type: disc;
    }}

    ul.bullet-list li {{
      margin-bottom: 3.5pt;
      text-align: justify;
      line-height: 1.30;
    }}

    ol.numbered-list {{
      margin: 2pt 0 6pt 0;
      padding-left: 18pt;
    }}

    ol.numbered-list li {{
      margin-bottom: 3.5pt;
      text-align: justify;
      line-height: 1.30;
    }}

    /* Figures and Captions */
    .figure-container {{
      text-align: center;
      margin: 6pt auto;
    }}

    .figure-container svg {{
      max-width: 100%;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    .figure-caption {{
      font-size: 9.5pt;
      font-weight: bold;
      font-style: italic;
      text-align: center;
      margin: 4pt 0 6pt 0;
    }}

    /* Tables */
    table.data-table {{
      width: 100%;
      border-collapse: collapse;
      margin: 5pt 0 8pt 0;
      font-size: 9pt;
      line-height: 1.25;
    }}

    table.data-table th, table.data-table td {{
      border: 1px solid #333333;
      padding: 3.5pt 5pt;
      text-align: left;
      vertical-align: middle;
    }}

    table.data-table th {{
      background-color: #f2f4f8;
      font-weight: bold;
    }}

    /* Signature Blocks */
    .sig-row {{
      display: flex;
      justify-content: space-between;
      margin-top: 25pt;
      font-size: 10pt;
    }}

    .sig-box {{
      width: 45%;
      text-align: left;
    }}

    .sig-box.right {{
      text-align: right;
    }}

    .sig-line {{
      margin-top: 30pt;
      border-top: 1px solid #000;
      display: inline-block;
      width: 180pt;
    }}

    .member-table {{
      width: 100%;
      margin: 15pt 0;
      border-collapse: collapse;
    }}

    .member-table td {{
      padding: 6pt 0;
      font-size: 10.5pt;
    }}
  </style>
</head>
<body>

  <!-- ==================== PAGE 1: TITLE PAGE ==================== -->
  <div class="page-box" id="page-1" style="justify-content: space-around; text-align: center; padding: 10mm 8mm;">
    <div>
      <div style="font-size: 18pt; font-weight: bold; margin-bottom: 4pt;">Project Report</div>
      <div style="font-size: 12pt; font-style: italic; margin-bottom: 6pt;">On</div>
      <div style="font-size: 11pt; font-weight: bold; font-style: italic; margin-bottom: 6pt;">
        A High-Precision Real-Time Kinematic (RTK) Differential Correction &amp; Geospatial Telemetry Ecosystem
      </div>
      <div style="font-size: 14pt; font-weight: bold; text-transform: uppercase; line-height: 1.34; max-width: 90%; margin: 0 auto 12pt auto;">
        NTRIP CASTER, NTRIP CLIENT AND NTRIP SERVER ON WEB/MOBILE PLATFORM
      </div>
      <div style="font-size: 10.5pt; margin-bottom: 2pt;">In partial fulfillment of requirements for the degree</div>
      <div style="font-size: 10.5pt; margin-bottom: 4pt;">of</div>
      <div style="font-size: 12.5pt; font-weight: bold;">BACHELOR OF TECHNOLOGY</div>
      <div style="font-size: 11pt; font-weight: bold;">IN</div>
      <div style="font-size: 12pt; font-weight: bold;">COMPUTER SCIENCE &amp; ENGINEERING</div>
      <div style="font-size: 11.5pt; font-weight: bold; margin-bottom: 14pt;">(ARTIFICIAL INTELLIGENCE AND DATA SCIENCE)</div>

      <div style="font-size: 11pt; font-weight: bold; margin-bottom: 6pt;">Submitted by:</div>
      <div style="display: flex; justify-content: space-around; max-width: 85%; margin: 0 auto 12pt auto; font-size: 10.5pt; font-weight: bold;">
        <div style="text-align: left;">
          Ashwatth Kumbhkar [23100BTCSAII14274]<br>
          Ashutosh Sengar [23100BTCSAII14273]
        </div>
        <div style="text-align: left;">
          Aman Goud [23100BTCSAII14265]
        </div>
      </div>

      <div style="font-size: 11pt; font-style: italic; margin-bottom: 3pt;">Under the guidance of</div>
      <div style="font-size: 12pt; font-weight: bold;">Prof. Juhi Shrivastava</div>
      <div style="font-size: 10pt; margin-bottom: 12pt;">Assistant Professor, Department of AI &amp; Data Science</div>
    </div>

    <div style="margin: 4pt 0;">
      <img src="data:image/png;base64,{logo_b64}" alt="SVVV Logo" style="height: 68px; width: auto;">
    </div>

    <div>
      <div style="font-size: 11pt; font-weight: bold; text-transform: uppercase;">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE</div>
      <div style="font-size: 11pt; font-weight: bold; text-transform: uppercase;">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
      <div style="font-size: 11pt; font-weight: bold; text-transform: uppercase; margin-bottom: 2pt;">DEPARTMENT OF ARTIFICIAL INTELLIGENCE &amp; DATA SCIENCE</div>
      <div style="font-size: 11pt; font-weight: bold;">JUL-DEC-2026</div>
    </div>
  </div>

  <!-- ==================== PAGE 2: DECLARATION ==================== -->
  <div class="page-box" id="page-2">
    <div class="page-body">
      <div class="prelim-header">
        <div class="inst-title">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE</div>
        <div class="inst-title">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
        <div class="dept-title">DEPARTMENT OF ARTIFICIAL INTELLIGENCE &amp; DATA SCIENCE</div>
      </div>

      <div style="text-align: center; font-size: 13pt; font-weight: bold; margin: 25pt 0 15pt 0;">DECLARATION</div>

      <p style="line-height: 1.5; font-size: 11pt; text-indent: 0; margin-bottom: 20pt;">
        We here declare that work which is being presented in the project entitled <b>"NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception"</b> in partial fulfillment of degree of Bachelor of Technology in Computer Science &amp; Engineering with specialization in Artificial Intelligence and Data Science is an authentic record of our work carried out under the supervision and guidance of <b>Prof. Juhi Shrivastava</b> of Artificial Intelligence &amp; Data Science. The matter embodied in this project has not been submitted for the award of any other degree.
      </p>

      <table class="member-table" style="margin-top: 30pt;">
        <tr>
          <td style="font-weight: bold; width: 45%;">Team member name</td>
          <td style="font-weight: bold; text-align: right;">Signature</td>
        </tr>
        <tr>
          <td>Ashwatth Kumbhkar [23100BTCSAII14274]</td>
          <td style="text-align: right;">______________________</td>
        </tr>
        <tr>
          <td>Aman Goud [23100BTCSAII14265]</td>
          <td style="text-align: right;">______________________</td>
        </tr>
        <tr>
          <td>Ashutosh Sengar [23100BTCSAII14273]</td>
          <td style="text-align: right;">______________________</td>
        </tr>
      </table>

      <div style="margin-top: 40pt; font-size: 11pt;">
        Date: ________________________
      </div>
    </div>
  </div>

  <!-- ==================== PAGE 3: APPROVAL SHEET ==================== -->
  <div class="page-box" id="page-3">
    <div class="page-body">
      <div class="prelim-header">
        <div class="inst-title">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE</div>
        <div class="inst-title">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
        <div class="dept-title">DEPARTMENT OF ARTIFICIAL INTELLIGENCE &amp; DATA SCIENCE</div>
      </div>

      <div style="text-align: center; font-size: 13pt; font-weight: bold; margin: 25pt 0 15pt 0;">PROJECT APPROVAL SHEET</div>

      <p style="line-height: 1.5; font-size: 11pt; text-indent: 0; margin-bottom: 25pt;">
        The following team has done the appropriate work related to the <b>"NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception"</b> in partial fulfillment for the award of Bachelor of Technology in Computer Science &amp; Engineering with specialization in Artificial Intelligence and Data Science of "SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY" and is being submitted to SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE.
      </p>

      <div style="font-weight: bold; font-size: 11pt; margin-bottom: 8pt;">Team:</div>
      <div style="font-size: 11pt; line-height: 1.8; margin-left: 15pt; margin-bottom: 50pt;">
        Ashwatth Kumbhkar (23100BTCSAII14274)<br>
        Aman Goud (23100BTCSAII14265)<br>
        Ashutosh Sengar (23100BTCSAII14273)
      </div>

      <div style="display: flex; justify-content: space-between; margin-top: 50pt; font-size: 11pt;">
        <div>
          <b>Internal Examiner</b><br><br>
          Date: ____________________
        </div>
        <div style="text-align: right;">
          <b>External Examiner</b><br><br>
          Date: ____________________
        </div>
      </div>
    </div>
  </div>

  <!-- ==================== PAGE 4: CERTIFICATE ==================== -->
  <div class="page-box" id="page-4">
    <div class="page-body">
      <div class="prelim-header">
        <div class="inst-title">SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE</div>
        <div class="inst-title">SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY</div>
        <div class="dept-title">DEPARTMENT OF ARTIFICIAL INTELLIGENCE &amp; DATA SCIENCE</div>
      </div>

      <div style="text-align: center; font-size: 13pt; font-weight: bold; margin: 20pt 0 15pt 0;">CERTIFICATE</div>

      <p style="line-height: 1.5; font-size: 10.5pt; text-indent: 0; margin-bottom: 30pt;">
        This is to certify that <b>Ashwatth Kumbhkar</b>, <b>Aman Goud</b>, and <b>Ashutosh Sengar</b> working in a team have satisfactorily completed the project entitled <b>"NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception"</b> under the guidance of <b>Prof. Juhi Shrivastava</b> in the partial fulfillment of the degree of Bachelor of Technology in Computer Science &amp; Engineering with specialization in Artificial Intelligence and Data Science awarded by SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY affiliated to SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE during the academic year <b>Jul-Dec-2026</b>.
      </p>

      <div class="sig-row" style="margin-top: 35pt;">
        <div class="sig-box">
          <b>Prof. Juhi Shrivastava</b><br>
          Project Guide &amp; Mentor<br>
          Department of AI &amp; Data Science
        </div>
        <div class="sig-box right">
          <b>Mr. Amit Dangi</b><br>
          Project Coordinator<br>
          SVIIT – SVVV, Indore
        </div>
      </div>

      <div class="sig-row" style="margin-top: 40pt;">
        <div class="sig-box">
          <b>Dr. Abhishek Singh Rathore</b><br>
          Head of Department<br>
          Department of AI &amp; Data Science
        </div>
        <div class="sig-box right">
          <b>Dr. Anand Rajavat</b><br>
          Dean Academic &amp; Director<br>
          SVIIT – SVVV, Indore
        </div>
      </div>
    </div>
  </div>

  <!-- ==================== PAGE 5: ACKNOWLEDGMENT ==================== -->
  <div class="page-box" id="page-5">
    <div class="page-body">
      <div style="text-align: center; font-size: 13pt; font-weight: bold; margin: 15pt 0 15pt 0;">ACKNOWLEDGMENT</div>

      <p>
        We are grateful to a number of persons for their advice and support during the time of completing our project work. First and foremost, our thanks go to <b>Prof. Juhi Shrivastava</b>, Project Guide and Mentor in the Department of Artificial Intelligence &amp; Data Science, for providing us valuable support and necessary help whenever required and also helping us explore new technologies by the help of her technical expertise. Her direction, supervision and constructive criticism were indeed the source of inspiration for us.
      </p>

      <p>
        We would also like to express our sincere gratitude towards <b>Dr. Abhishek Singh Rathore</b>, Head of the Department of Artificial Intelligence &amp; Data Science, and our Dean Academic &amp; Director <b>Dr. Anand Rajavat</b> for providing us valuable support and institutional resources.
      </p>

      <p>
        We are really indebted to <b>Mr. Amit Dangi</b>, Project Coordinator, for helping us in each aspect of our academic activities. We also owe our sincere thanks to all the faculty members of the Artificial Intelligence &amp; Data Science Department who have always been helpful.
      </p>

      <p>
        We forward our sincere thanks to all teaching and non-teaching staff of the Artificial Intelligence &amp; Data Science Department, SVVV Indore for providing necessary lab infrastructure, hardware serial interfaces, and their kind co-operation throughout our development sprints.
      </p>

      <p>
        We would like to thank our parents and family members, our classmates and our friends for their motivation and their valuable suggestions during the project. Last, but not the least, we thank all those people who have helped us directly or indirectly in accomplishing this work. It has been a privilege to study at <b>SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE</b>.
      </p>
    </div>
  </div>

  <!-- ==================== PAGE 6: ABSTRACT ==================== -->
  <div class="page-box" id="page-6">
    <div class="page-body">
      <div style="text-align: center; font-size: 13pt; font-weight: bold; margin: 15pt 0 15pt 0;">ABSTRACT</div>

      <p>
        Global Navigation Satellite Systems (GNSS) are fundamental to modern positioning, navigation, and timing infrastructure. However, standard standalone GNSS receivers are subject to atmospheric delays (ionospheric and tropospheric refraction), satellite orbital errors, and clock drifts, limiting positioning precision to several meters. Real-Time Kinematic (RTK) positioning overcomes these limitations by utilizing carrier-phase differential observations transmitted from a stationary reference base station to mobile rover receivers, achieving centimeter-level accuracy. Networked Transport of RTCM via Internet Protocol (NTRIP) is the international standard protocol (RTCM 10410.1) for disseminating these high-precision differential GNSS corrections over wireless IP networks.
      </p>

      <p>
        This report details the design, implementation, and empirical verification of an end-to-end, production-grade <b>"NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception"</b>. Built on modern asynchronous Python (Asyncio, FastAPI) and a responsive React 18 Single Page Application with WebSockets and Leaflet geospatial mapping, the system replaces costly proprietary closed-source broadcaster suites with an open, high-concurrency architecture.
      </p>

      <p>
        The platform features an asynchronous multi-client NTRIP Caster operating on port 2101, an autonomous NTRIP Server ingesting raw RTCM3 corrections from physical GNSS serial UART receivers or synthetic simulators with automatic backoff reconnection, and an authenticated NTRIP Client with rover positioning feedback. By integrating streaming 0xD3 preamble synchronization, 24-bit Qualcomm CRC-24Q parity validation, non-blocking asyncio ring buffers, and Write-Ahead Logged (WAL) SQLite persistence, the proposed system delivers sub-100ms distribution latency, eliminating proprietary vendor lock-in and providing a complete, hardware-ready platform for precision surveying, robotics, and agriculture.
      </p>
    </div>
  </div>

  <!-- ==================== PAGE 7: TABLE OF CONTENTS ==================== -->
  <div class="page-box" id="page-7">
    <div class="page-body">
      <div style="text-align: center; font-size: 13pt; font-weight: bold; margin: 15pt 0 12pt 0;">TABLE OF CONTENTS</div>

      <table class="data-table" style="font-size: 9.5pt;">
        <thead>
          <tr>
            <th style="width: 12%;">S.NO.</th>
            <th style="width: 73%;">TITLE</th>
            <th style="width: 15%; text-align: center;">PAGE NO.</th>
          </tr>
        </thead>
        <tbody>
          <tr><td>i.</td><td>Certificate</td><td style="text-align: center;">I</td></tr>
          <tr><td>ii.</td><td>Acknowledgment</td><td style="text-align: center;">II</td></tr>
          <tr><td>iii.</td><td>Abstract</td><td style="text-align: center;">III</td></tr>
          <tr><td colspan="3" style="font-weight: bold; background-color: #f8fafc;">CHAPTER 1 – INTRODUCTION</td></tr>
          <tr><td>1.1</td><td>Introduction</td><td style="text-align: center;">1</td></tr>
          <tr><td>1.2</td><td>Problem Statement</td><td style="text-align: center;">1</td></tr>
          <tr><td>1.3</td><td>Need for the Proper System</td><td style="text-align: center;">2</td></tr>
          <tr><td>1.4</td><td>Objectives</td><td style="text-align: center;">2</td></tr>
          <tr><td>1.5</td><td>Modules of the System</td><td style="text-align: center;">3</td></tr>
          <tr><td>1.6</td><td>Scope</td><td style="text-align: center;">3</td></tr>
          <tr><td colspan="3" style="font-weight: bold; background-color: #f8fafc;">CHAPTER 2 – LITERATURE SURVEY</td></tr>
          <tr><td>2.1</td><td>Existing System</td><td style="text-align: center;">4</td></tr>
          <tr><td>2.2</td><td>Proposed System</td><td style="text-align: center;">4</td></tr>
          <tr><td>2.3</td><td>Feasibility Study (Technical, Economical, Operational)</td><td style="text-align: center;">5</td></tr>
          <tr><td colspan="3" style="font-weight: bold; background-color: #f8fafc;">CHAPTER 3 – REQUIREMENTS ANALYSIS</td></tr>
          <tr><td>3.1</td><td>Method Used for Requirement Analysis</td><td style="text-align: center;">6</td></tr>
          <tr><td>3.2</td><td>Data Requirements</td><td style="text-align: center;">6</td></tr>
          <tr><td>3.3</td><td>Functional Requirements</td><td style="text-align: center;">7</td></tr>
          <tr><td>3.4</td><td>Non-Functional Requirements</td><td style="text-align: center;">7</td></tr>
          <tr><td>3.5</td><td>System Specifications (Hardware &amp; Software)</td><td style="text-align: center;">8</td></tr>
          <tr><td colspan="3" style="font-weight: bold; background-color: #f8fafc;">CHAPTER 4 – DESIGN</td></tr>
          <tr><td>4.1</td><td>Software Requirements Specification (Glossary &amp; Use Case Model)</td><td style="text-align: center;">9</td></tr>
          <tr><td>4.2</td><td>Conceptual Level Class Diagram</td><td style="text-align: center;">10</td></tr>
          <tr><td>4.3</td><td>Conceptual Level Activity Diagram</td><td style="text-align: center;">11</td></tr>
          <tr><td>4.4</td><td>Data Flow Diagram (Level 1)</td><td style="text-align: center;">12</td></tr>
          <tr><td>4.5</td><td>Database Design (ER Diagram)</td><td style="text-align: center;">13</td></tr>
          <tr><td colspan="3" style="font-weight: bold; background-color: #f8fafc;">CHAPTER 5 – SYSTEM MODELING</td></tr>
          <tr><td>5.1</td><td>Detailed Class Diagram</td><td style="text-align: center;">14</td></tr>
          <tr><td>5.2</td><td>Interaction Diagrams (Sequence &amp; Collaboration)</td><td style="text-align: center;">15</td></tr>
          <tr><td>5.3</td><td>State Diagram</td><td style="text-align: center;">16</td></tr>
          <tr><td>5.4</td><td>Testing &amp; Quality Assurance Summary</td><td style="text-align: center;">17</td></tr>
          <tr><td>5.5</td><td>Object Diagram</td><td style="text-align: center;">17</td></tr>
          <tr><td colspan="3" style="font-weight: bold; background-color: #f8fafc;">CHAPTER 6 – CONCLUSION &amp; FUTURE WORK</td></tr>
          <tr><td>6.1</td><td>Limitations of Project</td><td style="text-align: center;">18</td></tr>
          <tr><td>6.2</td><td>Challenges Faced (Real-World Issues)</td><td style="text-align: center;">18</td></tr>
          <tr><td>6.3</td><td>Future Enhancements</td><td style="text-align: center;">19</td></tr>
          <tr><td colspan="3" style="font-weight: bold; background-color: #f8fafc;">CHAPTER 7 – BIBLIOGRAPHY &amp; REFERENCES</td></tr>
          <tr><td>7.1–7.4</td><td>Reference Standards, Books, Documentation &amp; Snapshots</td><td style="text-align: center;">20</td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <!-- ==================== PAGE 8: CHAPTER 1 - INTRODUCTION ==================== -->
  <div class="page-box" id="page-8">
    <div class="page-body">
      <h1 class="chapter-title">CHAPTER 1<br>INTRODUCTION</h1>

      <h2 class="heading-2">1.1 Introduction</h2>
      <p>
        In the rapidly advancing arena of autonomous robotics, precision agriculture, and surveying, centimeter-level spatial positioning is a mandatory operational prerequisite. Standard standalone Global Navigation Satellite System (GNSS) receivers process satellite broadcast ephemerides and signal arrival times, but cannot compensate for atmospheric ionospheric/tropospheric delays, satellite orbital deviations, and clock jitter, leaving positioning precision degraded to several meters.
      </p>
      <p>
        Real-Time Kinematic (RTK) positioning resolves these inaccuracies by installing a stationary base station receiver at an accurately surveyed reference benchmark. By computing instantaneous differential carrier-phase corrections and transmitting them to mobile field rovers via standardized RTCM3 binary protocols, rovers eliminate common-mode errors and achieve real-time positioning with 1-to-2 centimeter precision.
      </p>
      <p>
        "NTRIP RTK Platform" is our engineered solution to democratize high-precision geospatial correction dissemination. Designed as a modern, asynchronous full-stack platform, it encapsulates RTCM binary streams over standard TCP/IP networks using the international RTCM 10410.1 (NTRIP) standard, replacing expensive closed-source proprietary casters with a modular, scalable, and fully observable software ecosystem.
      </p>

      <h2 class="heading-2">1.2 Problem Statement</h2>
      <p>
        Through comprehensive investigation of existing GNSS differential correction networks, our team identified four severe operational bottlenecks:
      </p>
      <ol class="numbered-list">
        <li><b>High Financial Barriers &amp; Proprietary Lock-In:</b> Commercial RTK correction subscriptions (e.g., Trimble VRSNow, Leica SmartNet) cost thousands of dollars annually per rover, creating insurmountable cost barriers for academic research and low-cost agricultural robotics.</li>
        <li><b>Lack of Observable Live Telemetry:</b> Legacy open-source casters (e.g., BKG BNC) run as opaque headless daemons lacking REST APIs, real-time WebSocket packet metrics, and interactive map interfaces.</li>
        <li><b>Brittle Cellular Reconnection:</b> Intermittent field cellular coverage frequently severs TCP sockets, causing unhandled connection deadlocks or sluggish reconnects in older software.</li>
      </ol>

      <h2 class="heading-2">1.3 Need for the Proper System</h2>
      <p>
        A "proper" system must automate differential correction routing while providing robust telemetry:
      </p>
      <ul class="bullet-list">
        <li>Eliminates proprietary hardware dependencies by supporting standard RS-232 serial UART and synthetic simulation feeds.</li>
        <li>Provides mathematical data integrity verification via 24-bit Qualcomm CRC-24Q parity validation.</li>
        <li>Delivers sub-100ms multi-client broadcasting through asynchronous non-blocking event loops.</li>
        <li>Enables real-time operational observability via WebSockets and an interactive Leaflet map dashboard.</li>
      </ul>
    </div>
  </div>

  <!-- ==================== PAGE 9: CHAPTER 1 (CONT.) OBJECTIVES, MODULES, SCOPE ==================== -->
  <div class="page-box" id="page-9">
    <div class="page-body">
      <h2 class="heading-2">1.4 Objectives</h2>
      <p>Our team set out to achieve the following specific technical and operational objectives:</p>
      <ul class="bullet-list">
        <li><b>Core Asynchronous NTRIP Caster:</b> Build a high-performance Python Asyncio TCP caster on port 2101 supporting sourcetable negotiation, HTTP Basic Authentication, and dynamic mountpoint broadcasting.</li>
        <li><b>Autonomous NTRIP Server:</b> Develop an ingestion server capable of acquiring raw RTCM3 streams from physical GNSS serial receivers (RS-232/USB) and synthetic generators with exponential backoff reconnection.</li>
        <li><b>High-Precision NTRIP Client:</b> Implement a subscriber client capable of parsing sourcetables, authenticating, streaming RTCM3 corrections, and computing simulated rover RTK trajectories.</li>
        <li><b>RTCM3 Decoder &amp; CRC-24Q Parity Engine:</b> Engineer a streaming frame parser that synchronizes on 0xD3 preambles, extracts payload lengths, classifies message types (1004, 1005, MSM4), and validates Qualcomm CRC-24Q checksums.</li>
        <li><b>Full-Stack Telemetry Dashboard:</b> Construct a responsive React 18 SPA with FastAPI REST APIs, SQLite WAL persistence, and real-time WebSockets for live Leaflet geospatial tracking.</li>
      </ul>

      <h2 class="heading-2">1.5 Modules of the System</h2>
      <p>The system is architected into five distinct but tightly integrated modules:</p>
      <ol class="numbered-list">
        <li><b>Authentication &amp; RBAC Module:</b> Manages user accounts, Bcrypt password hashing (12 salt rounds), 15-minute access JWTs, 7-day HTTP-only refresh cookies, and NTRIP Basic Auth credentials.</li>
        <li><b>NTRIP Caster &amp; Mountpoint Dispatcher:</b> Manages TCP sockets on port 2101, dynamic sourcetable publishing, client subscription ring buffers (`asyncio.Queue`), and multi-subscriber broadcasting.</li>
        <li><b>NTRIP Server &amp; Ingestion Engine:</b> Interfaces with hardware serial ports via PySerial, streams RTCM3 binary frames, and executes automatic reconnection loops upon socket drops.</li>
        <li><b>RTCM3 Parsing &amp; Parity Engine:</b> Identifies frame preambles, extracts payload bytes, calculates 24-bit parity checksums, and aggregates per-mountpoint message type statistics.</li>
        <li><b>Telemetry Bridge &amp; React Dashboard:</b> Dispatches sub-second throughput and coordinates over WebSockets, persisting session logs in SQLite WAL mode.</li>
      </ol>

      <h2 class="heading-2">1.6 Scope</h2>
      <p>
        The current scope encompasses dual-constellation (GPS and GLONASS) and multi-frequency (L1/L2) RTK differential correction dissemination over cellular (4G/5G) and Wi-Fi networks. It supports both physical GNSS hardware via RS-232 UART and laboratory simulation/replay modes. Future scope involves Virtual Reference Station (VRS) algorithmic grid generation and NTRIP over UDP (RTCM 10410.2).
      </p>
    </div>
  </div>

  <!-- ==================== PAGE 10: CHAPTER 2 - LITERATURE SURVEY ==================== -->
  <div class="page-box" id="page-10">
    <div class="page-body">
      <h1 class="chapter-title">CHAPTER 2<br>LITERATURE SURVEY</h1>

      <h2 class="heading-2">2.1 Existing System</h2>
      <p>
        We investigated existing GNSS differential correction platforms across academic and commercial domains:
      </p>
      <ul class="bullet-list">
        <li><b>How they work:</b> Traditional RTK networks rely on legacy C/C++ implementations such as BKG NtripBroadcaster or proprietary suites (Trimble Pivot Platform, Leica Spider). Base stations feed corrections via dedicated TCP ports, and clients connect over cellular modems to receive raw streams.</li>
        <li><b>Limitations:</b> Older open-source tools lack modern web interfaces, requiring complex static configuration files (`caster.conf`), manual daemon reloads, and external monitoring scripts. Proprietary enterprise platforms charge exorbitant licensing fees, lack hardware agnosticism, and prevent open programmatic telemetry access.</li>
      </ul>

      <h2 class="heading-2">2.2 Proposed System</h2>
      <p>
        The proposed platform unites modern asynchronous networking, streaming binary parsing, and interactive web technologies:
      </p>
      <ul class="bullet-list">
        <li><b>Adaptation:</b> Instead of monolithic blocking threads per client, we employ Python Asyncio coroutines managing non-blocking TCP streams on port 2101, dramatically reducing memory overhead.</li>
        <li><b>Innovation:</b> We incorporate an integrated streaming RTCM3 frame decoder with real-time Qualcomm CRC-24Q parity validation, an event-driven telemetry bridge publishing sub-second metrics over WebSockets, and dual-mode simulation tools for laboratory demonstration without physical hardware.</li>
      </ul>

      <h2 class="heading-2">2.3 Feasibility Study</h2>
      <h3 class="heading-3">2.3.1 Technical Feasibility</h3>
      <p>
        The project is technically sound. Python 3.13 provides native Asyncio primitives for high-concurrency TCP multiplexing. FastAPI and Uvicorn deliver microsecond REST latency, while React 18, Vite, and Leaflet provide lightweight, client-rendered geospatial mapping without requiring external map tile servers.
      </p>

      <h3 class="heading-3">2.3.2 Economical Feasibility</h3>
      <p>
        Development costs were minimized by relying entirely on open-source frameworks:
      </p>
      <ul class="bullet-list">
        <li><b>Core Backend &amp; Database:</b> Python, FastAPI, SQLite with WAL mode (Zero license cost).</li>
        <li><b>Frontend &amp; Visualization:</b> React 18, Tailwind CSS, Leaflet, Lucide Icons (MIT License).</li>
        <li><b>Hardware Readiness:</b> Compatible with low-cost multi-band receivers (u-blox ZED-F9P, ~\$200) as well as synthetic software simulation.</li>
      </ul>

      <h3 class="heading-3">2.3.3 Operational Feasibility</h3>
      <p>
        Field surveyors and researchers interact with the system via a clean, responsive web interface that operates on desktop and mobile devices. Real-time visual connection indicators, automated reconnection, and live packet counters eliminate manual debugging and significantly accelerate RTK field setups.
      </p>
    </div>
  </div>

  <!-- ==================== PAGE 11: CHAPTER 3 - REQUIREMENTS ANALYSIS ==================== -->
  <div class="page-box" id="page-11">
    <div class="page-body">
      <h1 class="chapter-title">CHAPTER 3<br>REQUIREMENTS ANALYSIS</h1>

      <h2 class="heading-2">3.1 Method Used for Requirement Analysis</h2>
      <p>
        We adopted an Agile Scrum Methodology across 12 weekly engineering sprints divided into five structured phases:
      </p>
      <ul class="bullet-list">
        <li><b>Phase 1 (Weeks 1–2):</b> Requirement formalization, NTRIP protocol analysis, GitFlow setup, and UML Use Case modeling.</li>
        <li><b>Phase 2 (Weeks 3–4):</b> Conceptual domain modeling, SQLite WAL schema design, and dynamic concurrency activity modeling.</li>
        <li><b>Phase 3 (Weeks 5–7):</b> Detailed UML Class diagrams, sequence message passing, and layered architectural packaging.</li>
        <li><b>Phase 4 (Weeks 8–10):</b> Core Asyncio Caster coding, RTCM3 CRC-24Q decoder, FastAPI REST/WebSocket endpoints, and React 18 dashboard.</li>
        <li><b>Phase 5 (Weeks 11–12):</b> Automated Pytest test suites (100% pass), hardware RS-232 UART validation, and deployment.</li>
      </ul>

      <h2 class="heading-2">3.2 Data Requirements</h2>
      <p>The platform manages structured telemetry, geodetic, and binary stream data:</p>
      <ul class="bullet-list">
        <li><b>Mountpoint &amp; Stream Data:</b> Mountpoint identifier, RTCM message format, carrier frequency, satellite constellations, surveyed base latitude/longitude/elevation, and active socket state.</li>
        <li><b>Telemetry &amp; Audit Logs:</b> Client IP, session duration, transmitted bytes, frame reception counts, CRC errors, and time-tagged security events.</li>
      </ul>

      <h2 class="heading-2">3.3 Functional Requirements</h2>
      <ol class="numbered-list">
        <li><b>Sourcetable &amp; Registration:</b> Caster must dynamically generate RTCM 10410.1 sourcetables and register mountpoints upon authenticated server uplink.</li>
        <li><b>Multi-Client Broadcasting:</b> Incoming RTCM3 frames must be broadcast to multiple client queues simultaneously without socket blocking.</li>
        <li><b>Frame Parsing &amp; CRC-24Q:</b> System must validate 0xD3 preambles and 24-bit parity checksums, discarding corrupt packets.</li>
        <li><b>Live WebSocket Telemetry:</b> Backend must broadcast real-time data rates, packet counts, and rover coordinates to connected dashboards.</li>
      </ol>

      <h2 class="heading-2">3.4 Non-Functional Requirements</h2>
      <ol class="numbered-list">
        <li><b>Distribution Latency:</b> Frame forwarding latency from server socket to client queues must remain under 100 ms.</li>
        <li><b>Concurrency &amp; Scalability:</b> Asynchronous event loop must support at least 1,000 concurrent client subscribers.</li>
      </ol>
    </div>
  </div>

  <!-- ==================== PAGE 12: CHAPTER 3 (CONT.) SYSTEM SPECIFICATIONS ==================== -->
  <div class="page-box" id="page-12">
    <div class="page-body">
      <h2 class="heading-2">3.4 Non-Functional Requirements (Cont.)</h2>
      <ol class="numbered-list" start="3">
        <li><b>Security:</b> All administrative API endpoints must enforce Bearer JWT authentication; passwords hashed with Bcrypt (12 rounds); Caster sockets protected by HTTP Basic Auth.</li>
        <li><b>Reliability &amp; Fault Tolerance:</b> The NTRIP Server must execute automatic exponential backoff retries upon socket disconnection, achieving >= 99.9% uptime.</li>
      </ol>

      <h2 class="heading-2">3.5 System Specifications</h2>
      <h3 class="heading-3">3.5.1 Hardware Specification (Server Side &amp; Base Station)</h3>
      <table class="data-table">
        <thead>
          <tr>
            <th style="width: 30%;">Hardware Component</th>
            <th>Specification &amp; Minimum Requirement</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold;">Host Processor</td>
            <td>Intel Core i5 / i7 (4+ physical cores) or ARM64 equivalent (Raspberry Pi 4/5).</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">System Memory (RAM)</td>
            <td>8 GB minimum (16 GB recommended for high-volume concurrent streaming).</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Primary Storage</td>
            <td>256 GB NVMe SSD for high-throughput SQLite Write-Ahead Logging.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Serial Interface (UART)</td>
            <td>RS-232 DB9 or USB-to-UART FTDI interface for GNSS receiver communication (115200 baud).</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">GNSS Hardware (Optional)</td>
            <td>Multi-band RTK Receiver (e.g., u-blox ZED-F9P, Trimble BD980) or Synthetic Simulator.</td>
          </tr>
        </tbody>
      </table>

      <h3 class="heading-3">3.5.2 Software Specification</h3>
      <table class="data-table">
        <thead>
          <tr>
            <th style="width: 30%;">Software Component</th>
            <th>Technology &amp; Version Specification</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="font-weight: bold;">Operating System</td>
            <td>Ubuntu 22.04 LTS Linux or Windows 10/11 (64-bit).</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Core Runtime &amp; Async I/O</td>
            <td>Python 3.13 with native <code>asyncio</code> event loop.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">REST API &amp; WebSockets</td>
            <td>FastAPI v0.115+ served by Uvicorn ASGI server with WebSockets support.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Persistence Tier</td>
            <td>SQLite 3.45+ configured with Write-Ahead Logging (WAL) and SQLAlchemy Async ORM.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Hardware Communication</td>
            <td>PySerial 3.5 for non-blocking serial port buffer ingestion.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Frontend SPA Architecture</td>
            <td>React.js 18, Vite, Tailwind CSS, Lucide React, and Leaflet.js with React-Leaflet.</td>
          </tr>
          <tr>
            <td style="font-weight: bold;">Testing &amp; Code Quality</td>
            <td>Pytest 8.x, Pytest-Asyncio, and Flake8 linter (100% test pass rate).</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>

  <!-- ==================== PAGE 13: CHAPTER 4 - DESIGN & USE CASE ==================== -->
  <div class="page-box" id="page-13">
    <div class="page-body">
      <h1 class="chapter-title">CHAPTER 4<br>DESIGN</h1>

      <h2 class="heading-2">4.1 Software Requirements Specification (SRS)</h2>
      <h3 class="heading-3">4.1.1 Glossary</h3>
      <ul class="bullet-list">
        <li><b>NTRIP Caster:</b> An HTTP/TCP server that acts as a broadcast proxy, receiving RTCM correction streams from sources and distributing them to authenticated clients.</li>
        <li><b>RTCM 10403.3:</b> Binary message format standard specifying differential GNSS observation data frames.</li>
        <li><b>CRC-24Q:</b> A 24-bit cyclic redundancy check polynomial ($D^{24} + D^{23} + D^{18} + D^{17} + D^{14} + D^{11} + D^{10} + D^7 + D^6 + D^5 + D^4 + D^3 + D + 1$) utilized in RTCM3 for robust parity verification.</li>
      </ul>

      <h3 class="heading-3">4.1.2 Supplementary Specifications</h3>
      <p>
        The system enforces non-blocking socket I/O using isolated queue buffers for each connected client. Slow rovers cannot degrade caster throughput or induce backpressure delays on upstream base station ingestion.
      </p>

      <h3 class="heading-3">4.1.3 Use Case Model</h3>
      <div class="figure-container">
        <!-- SVG Use Case Diagram -->
        <svg width="480" height="150" viewBox="0 0 600 200">
          <rect x="150" y="10" width="300" height="180" rx="10" fill="#f8fafc" stroke="#334155" stroke-dasharray="4"/>
          <text x="300" y="28" font-family="Times New Roman" font-size="11" font-weight="bold" text-anchor="middle">NTRIP RTK Platform System Boundary</text>
          
          <!-- Use Cases -->
          <ellipse cx="230" cy="55" rx="65" ry="16" fill="#e0e7ff" stroke="#4338ca"/>
          <text x="230" y="59" font-family="Times New Roman" font-size="9" text-anchor="middle">UC1: Authenticate &amp; Stream</text>
          
          <ellipse cx="370" cy="55" rx="65" ry="16" fill="#e0e7ff" stroke="#4338ca"/>
          <text x="370" y="59" font-family="Times New Roman" font-size="9" text-anchor="middle">UC2: Ingest RTCM3 Frames</text>
          
          <ellipse cx="300" cy="100" rx="70" ry="16" fill="#e0e7ff" stroke="#4338ca"/>
          <text x="300" y="104" font-family="Times New Roman" font-size="9" text-anchor="middle">UC3: Validate CRC-24Q Parity</text>
          
          <ellipse cx="230" cy="145" rx="65" ry="16" fill="#e0e7ff" stroke="#4338ca"/>
          <text x="230" y="149" font-family="Times New Roman" font-size="9" text-anchor="middle">UC4: Query Sourcetable</text>
          
          <ellipse cx="370" cy="145" rx="65" ry="16" fill="#e0e7ff" stroke="#4338ca"/>
          <text x="370" y="149" font-family="Times New Roman" font-size="9" text-anchor="middle">UC5: Monitor Live Telemetry</text>

          <!-- Actors -->
          <circle cx="50" cy="65" r="12" fill="#fff" stroke="#000" stroke-width="1.5"/>
          <line x1="50" y1="77" x2="50" y2="105" stroke="#000" stroke-width="1.5"/>
          <line x1="30" y1="88" x2="70" y2="88" stroke="#000" stroke-width="1.5"/>
          <line x1="50" y1="105" x2="35" y2="130" stroke="#000" stroke-width="1.5"/>
          <line x1="50" y1="105" x2="65" y2="130" stroke="#000" stroke-width="1.5"/>
          <text x="50" y="145" font-family="Times New Roman" font-size="9" font-weight="bold" text-anchor="middle">NTRIP Server<br>(Base Station)</text>

          <circle cx="550" cy="65" r="12" fill="#fff" stroke="#000" stroke-width="1.5"/>
          <line x1="550" y1="77" x2="550" y2="105" stroke="#000" stroke-width="1.5"/>
          <line x1="530" y1="88" x2="570" y2="88" stroke="#000" stroke-width="1.5"/>
          <line x1="550" y1="105" x2="535" y2="130" stroke="#000" stroke-width="1.5"/>
          <line x1="550" y1="105" x2="565" y2="130" stroke="#000" stroke-width="1.5"/>
          <text x="550" y="145" font-family="Times New Roman" font-size="9" font-weight="bold" text-anchor="middle">NTRIP Client<br>(Rover/Admin)</text>

          <!-- Links -->
          <line x1="70" y1="85" x2="165" y2="55" stroke="#334155" stroke-width="1"/>
          <line x1="70" y1="88" x2="305" y2="58" stroke="#334155" stroke-width="1"/>
          <line x1="530" y1="85" x2="435" y2="55" stroke="#334155" stroke-width="1"/>
          <line x1="530" y1="88" x2="295" y2="145" stroke="#334155" stroke-width="1"/>
          <line x1="530" y1="92" x2="435" y2="145" stroke="#334155" stroke-width="1"/>
        </svg>
      </div>
      <div class="figure-caption">Figure 4.1: UML Use Case Diagram – NTRIP RTK Correction Platform</div>
    </div>
  </div>

  <!-- ==================== PAGE 14: CHAPTER 4 (CONT.) CLASS & ACTIVITY DIAGRAMS ==================== -->
  <div class="page-box" id="page-14">
    <div class="page-body">
      <h2 class="heading-2">4.2 Conceptual Level Class Diagram</h2>
      <div class="figure-container">
        <!-- SVG Conceptual Class Diagram -->
        <svg width="500" height="110" viewBox="0 0 600 130">
          <!-- User Box -->
          <rect x="20" y="10" width="130" height="95" fill="#f8fafc" stroke="#334155"/>
          <rect x="20" y="10" width="130" height="22" fill="#e2e8f0" stroke="#334155"/>
          <text x="85" y="25" font-family="Times New Roman" font-size="10" font-weight="bold" text-anchor="middle">User</text>
          <text x="25" y="45" font-family="Times New Roman" font-size="8.5">+ id: int [PK]</text>
          <text x="25" y="60" font-family="Times New Roman" font-size="8.5">+ username: str</text>
          <text x="25" y="75" font-family="Times New Roman" font-size="8.5">+ role: RoleEnum</text>
          <text x="25" y="90" font-family="Times New Roman" font-size="8.5">+ password_hash: str</text>

          <!-- Mountpoint Box -->
          <rect x="230" y="10" width="140" height="95" fill="#f8fafc" stroke="#334155"/>
          <rect x="230" y="10" width="140" height="22" fill="#e2e8f0" stroke="#334155"/>
          <text x="300" y="25" font-family="Times New Roman" font-size="10" font-weight="bold" text-anchor="middle">Mountpoint</text>
          <text x="235" y="45" font-family="Times New Roman" font-size="8.5">+ name: str [PK]</text>
          <text x="235" y="60" font-family="Times New Roman" font-size="8.5">+ format: str</text>
          <text x="235" y="75" font-family="Times New Roman" font-size="8.5">+ latitude: float</text>
          <text x="235" y="90" font-family="Times New Roman" font-size="8.5">+ is_active: bool</text>

          <!-- Session Box -->
          <rect x="440" y="10" width="140" height="95" fill="#f8fafc" stroke="#334155"/>
          <rect x="440" y="10" width="140" height="22" fill="#e2e8f0" stroke="#334155"/>
          <text x="510" y="25" font-family="Times New Roman" font-size="10" font-weight="bold" text-anchor="middle">ClientSession</text>
          <text x="445" y="45" font-family="Times New Roman" font-size="8.5">+ session_id: str [PK]</text>
          <text x="445" y="60" font-family="Times New Roman" font-size="8.5">+ client_ip: str</text>
          <text x="445" y="75" font-family="Times New Roman" font-size="8.5">+ bytes_sent: int</text>
          <text x="445" y="90" font-family="Times New Roman" font-size="8.5">+ connected_at: time</text>

          <!-- Associations -->
          <line x1="150" y1="55" x2="230" y2="55" stroke="#000" stroke-width="1.2"/>
          <text x="180" y="50" font-family="Times New Roman" font-size="8">manages 1..*</text>
          <line x1="370" y1="55" x2="440" y2="55" stroke="#000" stroke-width="1.2"/>
          <text x="395" y="50" font-family="Times New Roman" font-size="8">hosts 0..*</text>
        </svg>
      </div>
      <div class="figure-caption">Figure 4.2: Conceptual Level Class Diagram</div>

      <h2 class="heading-2">4.3 Conceptual Level Activity Diagram</h2>
      <div class="figure-container">
        <!-- SVG Activity Diagram -->
        <svg width="490" height="105" viewBox="0 0 600 120">
          <circle cx="30" cy="55" r="10" fill="#000"/>
          <line x1="40" y1="55" x2="70" y2="55" stroke="#000" stroke-width="1.2"/>
          
          <rect x="70" y="40" width="90" height="30" rx="6" fill="#e0e7ff" stroke="#4338ca"/>
          <text x="115" y="58" font-family="Times New Roman" font-size="8.5" text-anchor="middle">Connect TCP (2101)</text>
          <line x1="160" y1="55" x2="190" y2="55" stroke="#000" stroke-width="1.2"/>

          <!-- Decision Diamond -->
          <polygon points="215,40 240,55 215,70 190,55" fill="#fef3c7" stroke="#d97706"/>
          <text x="215" y="58" font-family="Times New Roman" font-size="7.5" text-anchor="middle">Auth OK?</text>
          <line x1="240" y1="55" x2="270" y2="55" stroke="#000" stroke-width="1.2"/>
          <text x="250" y="50" font-family="Times New Roman" font-size="7">Yes</text>

          <!-- Fork Bar -->
          <rect x="270" y="25" width="6" height="60" fill="#000"/>
          <line x1="276" y1="35" x2="310" y2="35" stroke="#000" stroke-width="1.2"/>
          <line x1="276" y1="75" x2="310" y2="75" stroke="#000" stroke-width="1.2"/>

          <rect x="310" y="20" width="110" height="28" rx="5" fill="#e0f2fe" stroke="#0284c7"/>
          <text x="365" y="37" font-family="Times New Roman" font-size="8" text-anchor="middle">Validate CRC-24Q Frames</text>

          <rect x="310" y="62" width="110" height="28" rx="5" fill="#e0f2fe" stroke="#0284c7"/>
          <text x="365" y="79" font-family="Times New Roman" font-size="8" text-anchor="middle">Broadcast to Client Queues</text>

          <!-- Join Bar -->
          <line x1="420" y1="35" x2="450" y2="35" stroke="#000" stroke-width="1.2"/>
          <line x1="420" y1="75" x2="450" y2="75" stroke="#000" stroke-width="1.2"/>
          <rect x="450" y="25" width="6" height="60" fill="#000"/>

          <line x1="456" y1="55" x2="490" y2="55" stroke="#000" stroke-width="1.2"/>
          <rect x="490" y="40" width="80" height="30" rx="6" fill="#dcfce7" stroke="#16a34a"/>
          <text x="530" y="58" font-family="Times New Roman" font-size="8.5" text-anchor="middle">Update Telemetry</text>

          <line x1="570" y1="55" x2="590" y2="55" stroke="#000" stroke-width="1.2"/>
          <circle cx="590" cy="55" r="7" fill="#000"/>
          <circle cx="590" cy="55" r="10" fill="none" stroke="#000" stroke-width="1"/>
        </svg>
      </div>
      <div class="figure-caption">Figure 4.3: Conceptual Level Activity Diagram (Parallel Frame Ingestion &amp; Distribution)</div>
    </div>
  </div>

  <!-- ==================== PAGE 15: CHAPTER 4 (CONT.) DFD LEVEL 1 ==================== -->
  <div class="page-box" id="page-15">
    <div class="page-body">
      <h2 class="heading-2">4.4 Data Flow Diagram (Level 1)</h2>
      <div class="figure-container">
        <!-- SVG Level 1 DFD -->
        <svg width="510" height="190" viewBox="0 0 620 220">
          <!-- Entities -->
          <rect x="10" y="30" width="100" height="40" fill="#f1f5f9" stroke="#334155"/>
          <text x="60" y="54" font-family="Times New Roman" font-size="9" font-weight="bold" text-anchor="middle">GNSS Receiver /<br>NTRIP Server</text>

          <rect x="510" y="30" width="100" height="40" fill="#f1f5f9" stroke="#334155"/>
          <text x="560" y="54" font-family="Times New Roman" font-size="9" font-weight="bold" text-anchor="middle">NTRIP Client /<br>Field Rover</text>

          <rect x="510" y="140" width="100" height="40" fill="#f1f5f9" stroke="#334155"/>
          <text x="560" y="164" font-family="Times New Roman" font-size="9" font-weight="bold" text-anchor="middle">Web Dashboard<br>(React SPA)</text>

          <!-- Processes -->
          <circle cx="190" cy="50" r="30" fill="#dbeafe" stroke="#1d4ed8"/>
          <text x="190" y="47" font-family="Times New Roman" font-size="8" font-weight="bold" text-anchor="middle">1.0 Ingest &amp;</text>
          <text x="190" y="58" font-family="Times New Roman" font-size="8" font-weight="bold" text-anchor="middle">Authenticate</text>

          <circle cx="340" cy="50" r="30" fill="#dbeafe" stroke="#1d4ed8"/>
          <text x="340" y="47" font-family="Times New Roman" font-size="8" font-weight="bold" text-anchor="middle">2.0 Decode &amp;</text>
          <text x="340" y="58" font-family="Times New Roman" font-size="8" font-weight="bold" text-anchor="middle">CRC-24Q</text>

          <circle cx="270" cy="160" r="30" fill="#dbeafe" stroke="#1d4ed8"/>
          <text x="270" y="157" font-family="Times New Roman" font-size="8" font-weight="bold" text-anchor="middle">3.0 Telemetry</text>
          <text x="270" y="168" font-family="Times New Roman" font-size="8" font-weight="bold" text-anchor="middle">&amp; Persistence</text>

          <circle cx="430" cy="50" r="30" fill="#dbeafe" stroke="#1d4ed8"/>
          <text x="430" y="47" font-family="Times New Roman" font-size="8" font-weight="bold" text-anchor="middle">4.0 Dispatch</text>
          <text x="430" y="58" font-family="Times New Roman" font-size="8" font-weight="bold" text-anchor="middle">&amp; Broadcast</text>

          <!-- Data Store -->
          <line x1="170" y1="105" x2="310" y2="105" stroke="#334155" stroke-width="1.5"/>
          <line x1="170" y1="125" x2="310" y2="125" stroke="#334155" stroke-width="1.5"/>
          <text x="240" y="118" font-family="Times New Roman" font-size="8.5" font-weight="bold" text-anchor="middle">D1: SQLite Database (WAL)</text>

          <!-- Flows -->
          <line x1="110" y1="50" x2="160" y2="50" stroke="#000" stroke-width="1.2"/>
          <text x="135" y="44" font-family="Times New Roman" font-size="7" text-anchor="middle">RTCM3 Stream</text>

          <line x1="220" y1="50" x2="310" y2="50" stroke="#000" stroke-width="1.2"/>
          <text x="265" y="44" font-family="Times New Roman" font-size="7" text-anchor="middle">Raw Frames</text>

          <line x1="370" y1="50" x2="400" y2="50" stroke="#000" stroke-width="1.2"/>
          <text x="385" y="44" font-family="Times New Roman" font-size="7" text-anchor="middle">Verified</text>

          <line x1="460" y1="50" x2="510" y2="50" stroke="#000" stroke-width="1.2"/>
          <text x="485" y="44" font-family="Times New Roman" font-size="7" text-anchor="middle">Broadcast</text>

          <line x1="340" y1="80" x2="300" y2="135" stroke="#000" stroke-width="1.2"/>
          <text x="330" y="110" font-family="Times New Roman" font-size="7" text-anchor="middle">Stats</text>

          <line x1="300" y1="160" x2="510" y2="160" stroke="#000" stroke-width="1.2"/>
          <text x="400" y="154" font-family="Times New Roman" font-size="7" text-anchor="middle">WebSocket Live Telemetry</text>
        </svg>
      </div>
      <div class="figure-caption">Figure 4.4: Level 1 Data Flow Diagram (DFD) – RTCM Ingestion &amp; Distribution</div>

      <p style="margin-top: 15pt;">
        The Level 1 Data Flow Diagram illustrates the logical movement of RTCM data. Raw correction streams flow from GNSS receiver hardware through ingestion process 1.0, where authentication and mountpoint assignment occur. Frame decoder 2.0 performs 0xD3 synchronization and CRC-24Q validation. Verified packets are passed to process 4.0 for non-blocking distribution to connected rover queues, while stream telemetry is persisted in D1 and published via WebSockets to process 3.0 for dashboard display.
      </p>
    </div>
  </div>

  <!-- ==================== PAGE 16: CHAPTER 4 (CONT.) DATABASE DESIGN (ER DIAGRAM) ==================== -->
  <div class="page-box" id="page-16">
    <div class="page-body">
      <h2 class="heading-2">4.5 Database Design (ER Diagram)</h2>
      <div class="figure-container">
        <!-- SVG ER Diagram -->
        <svg width="510" height="195" viewBox="0 0 620 230">
          <!-- USERS -->
          <rect x="20" y="10" width="160" height="90" fill="#f8fafc" stroke="#1e293b"/>
          <rect x="20" y="10" width="160" height="20" fill="#3b82f6" stroke="#1e293b"/>
          <text x="100" y="24" font-family="Times New Roman" font-size="9.5" font-weight="bold" fill="#fff" text-anchor="middle">USERS</text>
          <text x="25" y="42" font-family="Times New Roman" font-size="8">PK  id: INTEGER</text>
          <text x="25" y="55" font-family="Times New Roman" font-size="8">UK  username: VARCHAR(50)</text>
          <text x="25" y="68" font-family="Times New Roman" font-size="8">    password_hash: VARCHAR(255)</text>
          <text x="25" y="81" font-family="Times New Roman" font-size="8">    role: VARCHAR(20)</text>
          <text x="25" y="94" font-family="Times New Roman" font-size="8">    created_at: DATETIME</text>

          <!-- MOUNTPOINTS -->
          <rect x="230" y="10" width="160" height="90" fill="#f8fafc" stroke="#1e293b"/>
          <rect x="230" y="10" width="160" height="20" fill="#3b82f6" stroke="#1e293b"/>
          <text x="310" y="24" font-family="Times New Roman" font-size="9.5" font-weight="bold" fill="#fff" text-anchor="middle">MOUNTPOINTS</text>
          <text x="235" y="42" font-family="Times New Roman" font-size="8">PK  id: INTEGER</text>
          <text x="235" y="55" font-family="Times New Roman" font-size="8">UK  name: VARCHAR(50)</text>
          <text x="235" y="68" font-family="Times New Roman" font-size="8">    format: VARCHAR(20)</text>
          <text x="235" y="81" font-family="Times New Roman" font-size="8">    latitude: FLOAT, longitude: FLOAT</text>
          <text x="235" y="94" font-family="Times New Roman" font-size="8">    is_active: BOOLEAN</text>

          <!-- SESSIONS -->
          <rect x="440" y="10" width="160" height="90" fill="#f8fafc" stroke="#1e293b"/>
          <rect x="440" y="10" width="160" height="20" fill="#3b82f6" stroke="#1e293b"/>
          <text x="520" y="24" font-family="Times New Roman" font-size="9.5" font-weight="bold" fill="#fff" text-anchor="middle">SESSIONS</text>
          <text x="445" y="42" font-family="Times New Roman" font-size="8">PK  id: INTEGER</text>
          <text x="445" y="55" font-family="Times New Roman" font-size="8">UK  session_id: VARCHAR(64)</text>
          <text x="445" y="68" font-family="Times New Roman" font-size="8">FK  mountpoint: VARCHAR(50)</text>
          <text x="445" y="81" font-family="Times New Roman" font-size="8">    client_ip: VARCHAR(45)</text>
          <text x="445" y="94" font-family="Times New Roman" font-size="8">    bytes_sent: INTEGER</text>

          <!-- RTCM_STATS -->
          <rect x="120" y="130" width="160" height="85" fill="#f8fafc" stroke="#1e293b"/>
          <rect x="120" y="130" width="160" height="20" fill="#3b82f6" stroke="#1e293b"/>
          <text x="200" y="144" font-family="Times New Roman" font-size="9.5" font-weight="bold" fill="#fff" text-anchor="middle">RTCM_STATS</text>
          <text x="125" y="162" font-family="Times New Roman" font-size="8">PK  id: INTEGER</text>
          <text x="125" y="175" font-family="Times New Roman" font-size="8">FK  mountpoint: VARCHAR(50)</text>
          <text x="125" y="188" font-family="Times New Roman" font-size="8">    msg_type: INTEGER</text>
          <text x="125" y="201" font-family="Times New Roman" font-size="8">    count: INTEGER, crc_errors: INT</text>

          <!-- SYSTEM_EVENTS -->
          <rect x="340" y="130" width="160" height="85" fill="#f8fafc" stroke="#1e293b"/>
          <rect x="340" y="130" width="160" height="20" fill="#3b82f6" stroke="#1e293b"/>
          <text x="420" y="144" font-family="Times New Roman" font-size="9.5" font-weight="bold" fill="#fff" text-anchor="middle">SYSTEM_EVENTS</text>
          <text x="345" y="162" font-family="Times New Roman" font-size="8">PK  id: INTEGER</text>
          <text x="345" y="175" font-family="Times New Roman" font-size="8">    timestamp: DATETIME</text>
          <text x="345" y="188" font-family="Times New Roman" font-size="8">    event_type: VARCHAR(30)</text>
          <text x="345" y="201" font-family="Times New Roman" font-size="8">    description: TEXT, source_ip: STR</text>

          <!-- Relationships -->
          <line x1="180" y1="55" x2="230" y2="55" stroke="#000" stroke-width="1.2"/>
          <line x1="390" y1="55" x2="440" y2="55" stroke="#000" stroke-width="1.2"/>
          <line x1="280" y1="100" x2="230" y2="130" stroke="#000" stroke-width="1.2"/>
        </svg>
      </div>
      <div class="figure-caption">Figure 4.5: Database Design – Entity-Relationship (ER) Diagram</div>

      <p style="margin-top: 10pt;">
        The entity-relationship model establishes relational consistency across mountpoints, user credentials, active rover sessions, and stream health metrics. The schema is implemented in SQLite with Write-Ahead Logging (WAL) enabled, allowing high-frequency concurrent read and write operations without database locking during live multi-rover broadcasts.
      </p>
    </div>
  </div>

  <!-- ==================== PAGE 17: CHAPTER 5 - DETAILED CLASS & SEQUENCE ==================== -->
  <div class="page-box" id="page-17">
    <div class="page-body">
      <h1 class="chapter-title">CHAPTER 5<br>SYSTEM MODELING</h1>

      <h2 class="heading-2">5.1 Detailed Class Diagram</h2>
      <div class="figure-container">
        <!-- SVG Detailed Class Diagram -->
        <svg width="510" height="110" viewBox="0 0 620 135">
          <!-- NtripCaster -->
          <rect x="10" y="10" width="180" height="115" fill="#f8fafc" stroke="#334155"/>
          <rect x="10" y="10" width="180" height="20" fill="#e2e8f0" stroke="#334155"/>
          <text x="100" y="24" font-family="Times New Roman" font-size="9" font-weight="bold" text-anchor="middle">NtripCaster</text>
          <text x="15" y="42" font-family="Times New Roman" font-size="8">- host: str, port: int (2101)</text>
          <text x="15" y="54" font-family="Times New Roman" font-size="8">- mountpoints: Dict[str, Queue]</text>
          <text x="15" y="66" font-family="Times New Roman" font-size="8">- sessions: Dict[str, ClientSession]</text>
          <text x="15" y="82" font-family="Times New Roman" font-size="8">+ start(): Coroutine</text>
          <text x="15" y="94" font-family="Times New Roman" font-size="8">+ handle_connection(r, w): None</text>
          <text x="15" y="106" font-family="Times New Roman" font-size="8">+ broadcast_frame(mnt, data): int</text>
          <text x="15" y="118" font-family="Times New Roman" font-size="8">+ get_sourcetable(): bytes</text>

          <!-- Rtcm3Decoder -->
          <rect x="220" y="10" width="180" height="115" fill="#f8fafc" stroke="#334155"/>
          <rect x="220" y="10" width="180" height="20" fill="#e2e8f0" stroke="#334155"/>
          <text x="310" y="24" font-family="Times New Roman" font-size="9" font-weight="bold" text-anchor="middle">Rtcm3Decoder</text>
          <text x="225" y="42" font-family="Times New Roman" font-size="8">- buffer: bytearray</text>
          <text x="225" y="54" font-family="Times New Roman" font-size="8">- crc_table: List[int]</text>
          <text x="225" y="66" font-family="Times New Roman" font-size="8">- stats: Dict[int, int]</text>
          <text x="225" y="82" font-family="Times New Roman" font-size="8">+ feed(data: bytes): List[Frame]</text>
          <text x="225" y="94" font-family="Times New Roman" font-size="8">+ verify_crc24q(frame: bytes): bool</text>
          <text x="225" y="106" font-family="Times New Roman" font-size="8">+ parse_header(frame): Tuple[int, int]</text>
          <text x="225" y="118" font-family="Times New Roman" font-size="8">+ reset(): None</text>

          <!-- TelemetryManager -->
          <rect x="430" y="10" width="180" height="115" fill="#f8fafc" stroke="#334155"/>
          <rect x="430" y="10" width="180" height="20" fill="#e2e8f0" stroke="#334155"/>
          <text x="520" y="24" font-family="Times New Roman" font-size="9" font-weight="bold" text-anchor="middle">TelemetryManager</text>
          <text x="435" y="42" font-family="Times New Roman" font-size="8">- ws_clients: Set[WebSocket]</text>
          <text x="435" y="54" font-family="Times New Roman" font-size="8">- db_session: AsyncSession</text>
          <text x="435" y="66" font-family="Times New Roman" font-size="8">- event_queue: asyncio.Queue</text>
          <text x="435" y="82" font-family="Times New Roman" font-size="8">+ register_ws(ws): None</text>
          <text x="435" y="94" font-family="Times New Roman" font-size="8">+ emit_metrics(payload: dict): None</text>
          <text x="435" y="106" font-family="Times New Roman" font-size="8">+ log_event(event: str, lvl: str): None</text>
          <text x="435" y="118" font-family="Times New Roman" font-size="8">+ export_audit_csv(): bytes</text>
        </svg>
      </div>
      <div class="figure-caption">Figure 5.1: Detailed Class Diagram with Methods &amp; Visibility Modifiers</div>

      <h2 class="heading-2">5.2 Interaction Diagrams</h2>
      <h3 class="heading-3">5.2.1 Sequence Diagram (RTCM Ingestion &amp; Live Synchronization)</h3>
      <div class="figure-container">
        <!-- SVG Sequence Diagram -->
        <svg width="490" height="110" viewBox="0 0 600 130">
          <!-- Lifelines -->
          <rect x="20" y="10" width="80" height="20" fill="#1e293b"/><text x="60" y="23" font-family="Times New Roman" font-size="8" fill="#fff" text-anchor="middle">NTRIP Server</text>
          <rect x="150" y="10" width="80" height="20" fill="#1e293b"/><text x="190" y="23" font-family="Times New Roman" font-size="8" fill="#fff" text-anchor="middle">TCP Caster</text>
          <rect x="280" y="10" width="80" height="20" fill="#1e293b"/><text x="320" y="23" font-family="Times New Roman" font-size="8" fill="#fff" text-anchor="middle">RTCM Decoder</text>
          <rect x="410" y="10" width="80" height="20" fill="#1e293b"/><text x="450" y="23" font-family="Times New Roman" font-size="8" fill="#fff" text-anchor="middle">Client Queue</text>
          <rect x="510" y="10" width="80" height="20" fill="#1e293b"/><text x="550" y="23" font-family="Times New Roman" font-size="8" fill="#fff" text-anchor="middle">Web Dashboard</text>

          <line x1="60" y1="30" x2="60" y2="125" stroke="#94a3b8" stroke-dasharray="2"/>
          <line x1="190" y1="30" x2="190" y2="125" stroke="#94a3b8" stroke-dasharray="2"/>
          <line x1="320" y1="30" x2="320" y2="125" stroke="#94a3b8" stroke-dasharray="2"/>
          <line x1="450" y1="30" x2="450" y2="125" stroke="#94a3b8" stroke-dasharray="2"/>
          <line x1="550" y1="30" x2="550" y2="125" stroke="#94a3b8" stroke-dasharray="2"/>

          <!-- Messages -->
          <line x1="60" y1="45" x2="190" y2="45" stroke="#000" stroke-width="1.2"/>
          <text x="125" y="40" font-family="Times New Roman" font-size="7" text-anchor="middle">1: SOURCE /BASE_RTCM3</text>

          <line x1="190" y1="60" x2="60" y2="60" stroke="#000" stroke-width="1.2" stroke-dasharray="3"/>
          <text x="125" y="55" font-family="Times New Roman" font-size="7" text-anchor="middle">2: ICY 200 OK</text>

          <line x1="60" y1="75" x2="190" y2="75" stroke="#000" stroke-width="1.2"/>
          <text x="125" y="70" font-family="Times New Roman" font-size="7" text-anchor="middle">3: Binary Stream</text>

          <line x1="190" y1="85" x2="320" y2="85" stroke="#000" stroke-width="1.2"/>
          <text x="255" y="80" font-family="Times New Roman" font-size="7" text-anchor="middle">4: feed(binary_chunk)</text>

          <line x1="320" y1="100" x2="450" y2="100" stroke="#000" stroke-width="1.2"/>
          <text x="385" y="95" font-family="Times New Roman" font-size="7" text-anchor="middle">5: put_nowait(verified_frame)</text>

          <line x1="190" y1="115" x2="550" y2="115" stroke="#000" stroke-width="1.2"/>
          <text x="370" y="110" font-family="Times New Roman" font-size="7" text-anchor="middle">6: WSS emit("telemetry_update", stats)</text>
        </svg>
      </div>
      <div class="figure-caption">Figure 5.2: UML Sequence Diagram – Multi-Tier Ingestion &amp; Live WebSocket Synchronization</div>
    </div>
  </div>

  <!-- ==================== PAGE 18: CHAPTER 5 (CONT.) COLLABORATION, STATE & TESTING ==================== -->
  <div class="page-box" id="page-18">
    <div class="page-body">
      <h3 class="heading-3">5.2.2 Collaboration Diagram</h3>
      <div class="figure-container">
        <!-- SVG Collaboration Diagram -->
        <svg width="480" height="85" viewBox="0 0 600 100">
          <rect x="20" y="30" width="110" height="35" fill="#f8fafc" stroke="#334155"/>
          <text x="75" y="52" font-family="Times New Roman" font-size="8.5" font-weight="bold" text-anchor="middle">1: NtripServer</text>

          <rect x="230" y="30" width="120" height="35" fill="#f8fafc" stroke="#334155"/>
          <text x="290" y="52" font-family="Times New Roman" font-size="8.5" font-weight="bold" text-anchor="middle">2: AsyncTcpCaster</text>

          <rect x="450" y="30" width="130" height="35" fill="#f8fafc" stroke="#334155"/>
          <text x="515" y="52" font-family="Times New Roman" font-size="8.5" font-weight="bold" text-anchor="middle">3: SubscriberQueue</text>

          <line x1="130" y1="47" x2="230" y2="47" stroke="#000" stroke-width="1.2"/>
          <text x="180" y="40" font-family="Times New Roman" font-size="7.5" text-anchor="middle">1.1 Ingest (TCP 2101)</text>

          <line x1="350" y1="47" x2="450" y2="47" stroke="#000" stroke-width="1.2"/>
          <text x="400" y="40" font-family="Times New Roman" font-size="7.5" text-anchor="middle">1.2 Enqueue Frame</text>
        </svg>
      </div>
      <div class="figure-caption">Figure 5.3: UML Collaboration Diagram (Module Interaction)</div>

      <h2 class="heading-2">5.3 State Diagram</h2>
      <div class="figure-container">
        <!-- SVG State Diagram -->
        <svg width="500" height="85" viewBox="0 0 600 100">
          <circle cx="30" cy="50" r="10" fill="#000"/>
          <line x1="40" y1="50" x2="70" y2="50" stroke="#000" stroke-width="1.2"/>

          <rect x="70" y="35" width="85" height="30" rx="6" fill="#f1f5f9" stroke="#475569"/>
          <text x="112" y="53" font-family="Times New Roman" font-size="8.5" text-anchor="middle">DISCONNECTED</text>

          <line x1="155" y1="50" x2="195" y2="50" stroke="#000" stroke-width="1.2"/>
          <text x="175" y="43" font-family="Times New Roman" font-size="7" text-anchor="middle">TCP SYN</text>

          <rect x="195" y="35" width="95" height="30" rx="6" fill="#fef3c7" stroke="#d97706"/>
          <text x="242" y="53" font-family="Times New Roman" font-size="8.5" text-anchor="middle">AUTHENTICATING</text>

          <line x1="290" y1="50" x2="330" y2="50" stroke="#000" stroke-width="1.2"/>
          <text x="310" y="43" font-family="Times New Roman" font-size="7" text-anchor="middle">ICY 200</text>

          <rect x="330" y="35" width="85" height="30" rx="6" fill="#dcfce7" stroke="#16a34a"/>
          <text x="372" y="53" font-family="Times New Roman" font-size="8.5" text-anchor="middle">STREAMING</text>

          <line x1="415" y1="50" x2="455" y2="50" stroke="#000" stroke-width="1.2"/>
          <text x="435" y="43" font-family="Times New Roman" font-size="7" text-anchor="middle">Socket Drop</text>

          <rect x="455" y="35" width="95" height="30" rx="6" fill="#fee2e2" stroke="#dc2626"/>
          <text x="502" y="53" font-family="Times New Roman" font-size="8.5" text-anchor="middle">RECONNECTING</text>

          <line x1="550" y1="50" x2="575" y2="50" stroke="#000" stroke-width="1.2"/>
          <circle cx="585" cy="50" r="7" fill="#000"/>
          <circle cx="585" cy="50" r="10" fill="none" stroke="#000" stroke-width="1"/>
        </svg>
      </div>
      <div class="figure-caption">Figure 5.4: State Machine Diagram (NTRIP Lifecycle FSM)</div>

      <h2 class="heading-2">5.4 Testing &amp; Quality Assurance Summary</h2>
      <p>
        Automated multi-tier verification was implemented using Pytest and Pytest-Asyncio. The test harness exercises RTCM3 frame extraction, 24-bit Qualcomm CRC-24Q parity validation against known test vectors, HTTP Basic Auth challenge/response flows, concurrent client queue distribution, and SQLite WAL persistence contracts, achieving a 100% automated pass rate across all modules.
      </p>

      <h2 class="heading-2">5.5 Object Diagram</h2>
    </div>
  </div>

  <!-- ==================== PAGE 19: CHAPTER 5 (CONT.) OBJECT DIAGRAM ==================== -->
  <div class="page-box" id="page-19">
    <div class="page-body">
      <h2 class="heading-2">5.5 Object Diagram (Runtime Instance Snapshot)</h2>
      <div class="figure-container" style="margin-top: 20pt;">
        <!-- SVG Object Diagram -->
        <svg width="510" height="150" viewBox="0 0 620 180">
          <!-- server1 Instance -->
          <rect x="20" y="20" width="165" height="65" fill="#f8fafc" stroke="#334155"/>
          <rect x="20" y="20" width="165" height="18" fill="#e2e8f0" stroke="#334155"/>
          <text x="102" y="33" font-family="Times New Roman" font-size="8.5" font-weight="bold" text-anchor="middle">server1 : NtripServer</text>
          <text x="25" y="50" font-family="Times New Roman" font-size="8">source_mode = 'SIMULATOR'</text>
          <text x="25" y="62" font-family="Times New Roman" font-size="8">mountpoint = 'BASE_RTCM3'</text>
          <text x="25" y="74" font-family="Times New Roman" font-size="8">reconnect_delay = 1.0</text>

          <!-- caster1 Instance -->
          <rect x="235" y="20" width="170" height="75" fill="#f8fafc" stroke="#334155"/>
          <rect x="235" y="20" width="170" height="18" fill="#e2e8f0" stroke="#334155"/>
          <text x="320" y="33" font-family="Times New Roman" font-size="8.5" font-weight="bold" text-anchor="middle">caster1 : NtripCaster</text>
          <text x="240" y="50" font-family="Times New Roman" font-size="8">port = 2101</text>
          <text x="240" y="62" font-family="Times New Roman" font-size="8">active_mountpoints = 1</text>
          <text x="240" y="74" font-family="Times New Roman" font-size="8">active_clients = 2</text>
          <text x="240" y="86" font-family="Times New Roman" font-size="8">status = 'RUNNING'</text>

          <!-- client1 Instance -->
          <rect x="450" y="20" width="150" height="65" fill="#f8fafc" stroke="#334155"/>
          <rect x="450" y="20" width="150" height="18" fill="#e2e8f0" stroke="#334155"/>
          <text x="525" y="33" font-family="Times New Roman" font-size="8.5" font-weight="bold" text-anchor="middle">roverClient1 : NtripClient</text>
          <text x="455" y="50" font-family="Times New Roman" font-size="8">mountpoint = 'BASE_RTCM3'</text>
          <text x="455" y="62" font-family="Times New Roman" font-size="8">lat = 22.7196, lon = 75.8577</text>
          <text x="455" y="74" font-family="Times New Roman" font-size="8">rtk_fix = True</text>

          <!-- rtcmFrame1 Instance -->
          <rect x="130" y="115" width="170" height="55" fill="#f8fafc" stroke="#334155"/>
          <rect x="130" y="115" width="170" height="18" fill="#e2e8f0" stroke="#334155"/>
          <text x="215" y="128" font-family="Times New Roman" font-size="8.5" font-weight="bold" text-anchor="middle">frame1004 : RtcmFrame</text>
          <text x="135" y="145" font-family="Times New Roman" font-size="8">message_type = 1004</text>
          <text x="135" y="157" font-family="Times New Roman" font-size="8">payload_bytes = 74, crc_valid = True</text>

          <!-- Links -->
          <line x1="185" y1="50" x2="235" y2="50" stroke="#000" stroke-width="1.2"/>
          <text x="210" y="44" font-family="Times New Roman" font-size="7.5" text-anchor="middle">streams</text>

          <line x1="405" y1="50" x2="450" y2="50" stroke="#000" stroke-width="1.2"/>
          <text x="428" y="44" font-family="Times New Roman" font-size="7.5" text-anchor="middle">broadcasts</text>

          <line x1="280" y1="95" x2="240" y2="115" stroke="#000" stroke-width="1.2"/>
        </svg>
      </div>
      <div class="figure-caption">Figure 5.5: Object Diagram (Runtime Instance Snapshot – Indore Base &amp; Rover)</div>

      <p style="margin-top: 25pt;">
        Figure 5.5 captures the runtime instance topology during an active RTK session. An autonomous <code>server1</code> instance connects to <code>caster1</code> on port 2101, registering mountpoint <code>BASE_RTCM3</code>. As binary chunks arrive, <code>frame1004</code> instances are validated via CRC-24Q and broadcast to connected rovers, such as <code>roverClient1</code> located in Indore (22.7196° N, 75.8577° E), securing centimeter-level carrier-phase RTK fix positioning.
      </p>
    </div>
  </div>

  <!-- ==================== PAGE 20: CHAPTER 6 - CONCLUSION & FUTURE WORK ==================== -->
  <div class="page-box" id="page-20">
    <div class="page-body">
      <h1 class="chapter-title">CHAPTER 6<br>CONCLUSION &amp; FUTURE WORK</h1>

      <h2 class="heading-2">6.1 Limitations of Project</h2>
      <ul class="bullet-list">
        <li><b>Single-Baseline Geometry:</b> The system currently performs baseline differential corrections from single reference stations; networked Virtual Reference Station (VRS) triangular interpolation is planned for future phases.</li>
        <li><b>NTRIP over TCP Dependency:</b> While NTRIP v1.0 and v2.0 over TCP are fully supported, UDP-based real-time transport (RTCM 10410.2) is not yet incorporated.</li>
        <li><b>Hardware Compatibility Testing:</b> Serial hardware ingestion was verified on u-blox ZED-F9P and standard FTDI USB-UART adapters; specialized high-baud proprietary interfaces require individual testing.</li>
      </ul>

      <h2 class="heading-2">6.2 Challenges Faced (Real-World Issues)</h2>
      <p>During the full-stack asynchronous implementation, our engineering team resolved three major technical hurdles:</p>
      <ol class="numbered-list">
        <li><b>Asynchronous Ring Buffer Backpressure:</b> When mobile rovers experienced weak cellular signal, their TCP socket write buffers stalled, creating backpressure that degraded the entire caster. We refactored client dispatch to isolated <code>asyncio.Queue</code> buffers that discard overflow frames for sluggish clients while preserving full throughput for healthy subscribers.</li>
        <li><b>Bit-Level Qualcomm CRC-24Q Implementation:</b> Computing CRC-24Q bit-by-bit in pure Python introduced microsecond bottlenecks under multi-client loads. We precomputed a 256-element lookup table in memory, reducing parity calculation time from 4.2 ms to 0.12 ms per kilobyte.</li>
        <li><b>SQLite Concurrency Under High Load:</b> Concurrent WebSocket telemetry logging produced database lock exceptions. We configured SQLite in Write-Ahead Logging (WAL) mode with a 5000ms busy timeout, enabling simultaneous asynchronous reads and writes without thread starvation.</li>
      </ol>

      <h2 class="heading-2">6.3 Future Enhancements</h2>
      <ul class="bullet-list">
        <li><b>Network RTK &amp; VRS Generator:</b> Implementing algorithmic Voronoi cell triangulation to compute synthetic virtual base observations tailored to mobile rovers based on their NMEA GGA feedback.</li>
        <li><b>Progressive Web App (PWA) Offline Caching:</b> Packaging the React dashboard with Service Workers for offline survey site inspection and cached map tile rendering.</li>
        <li><b>Multi-GNSS Constellation MSM7 Expansion:</b> Adding full decoding support for RTCM MSM7 high-resolution pseudorange and phase observations for Galileo and BeiDou-3 satellites.</li>
      </ul>
    </div>
  </div>

  <!-- ==================== PAGE 21: CHAPTER 7 - BIBLIOGRAPHY & REFERENCES ==================== -->
  <div class="page-box" id="page-21">
    <div class="page-body">
      <h1 class="chapter-title">CHAPTER 7<br>BIBLIOGRAPHY &amp; REFERENCES</h1>

      <h2 class="heading-2">7.1 Statutory Policy &amp; Geodetic Standards</h2>
      <ol class="numbered-list">
        <li>Radio Technical Commission for Maritime Services. (2011). <i>RTCM Standard 10410.1: Networked Transport of RTCM via Internet Protocol (NTRIP) - Version 2.0</i>. RTCM Special Committee No. 104, Arlington, VA.</li>
        <li>Radio Technical Commission for Maritime Services. (2016). <i>RTCM Standard 10403.3: Differential GNSS (Global Navigation Satellite Systems) Services - Version 3</i>. Arlington, VA.</li>
        <li>National Marine Electronics Association. (2002). <i>NMEA 0183 Standard for Interfacing Marine Electronic Devices (Version 3.01)</i>. Severna Park, MD.</li>
      </ol>

      <h2 class="heading-2">7.2 Software Engineering &amp; Positioning Reference Books</h2>
      <ol class="numbered-list" start="4">
        <li>Teunissen, P. J. G., &amp; Montenbruck, O. (Eds.). (2017). <i>Springer Handbook of Global Navigation Satellite Systems</i>. Cham: Springer International Publishing.</li>
        <li>Hofmann-Wellenhof, B., Lichtenegger, H., &amp; Wasle, E. (2008). <i>GNSS – Global Navigation Satellite Systems: GPS, GLONASS, Galileo, and more</i>. Springer Vienna.</li>
        <li>Sommerville, I. (2015). <i>Software Engineering</i> (10th ed.). Pearson Education.</li>
        <li>Booch, G., Rumbaugh, J., &amp; Jacobson, I. (2005). <i>The Unified Modeling Language User Guide</i>. Addison-Wesley.</li>
      </ol>

      <h2 class="heading-2">7.3 Cloud Infrastructure &amp; Framework Documentation</h2>
      <ol class="numbered-list" start="8">
        <li>FastAPI Software Foundation. (2026). <i>FastAPI Modern Asynchronous Web Framework Documentation</i>. Retrieved from https://fastapi.tiangolo.com/</li>
        <li>React.js 18 &amp; Leaflet.js Official Architecture Documentation. Retrieved from https://react.dev/ and https://leafletjs.com/</li>
        <li>Python Software Foundation. (2026). <i>Asyncio – Asynchronous I/O Documentation</i>. Retrieved from https://docs.python.org/3/library/asyncio.html</li>
        <li>Federal Agency for Cartography and Geodesy (BKG). (2024). <i>BNC – BKG Ntrip Client and Broadcaster Documentation</i>. Frankfurt, Germany.</li>
      </ol>

      <h2 class="heading-2">7.4 System Implementation Snapshots</h2>
      <p style="margin-top: 8pt;">
        The implemented platform includes the Multi-Client Async NTRIP Caster listening on TCP port 2101, the Autonomous NTRIP Ingestion Server with PySerial UART support, the RTCM3 CRC-24Q streaming validation engine, the WebSocket live telemetry bridge, and the interactive React-Leaflet GIS tracking dashboard rendering base station and rover coordinates in real time.
      </p>
    </div>
  </div>

</body>
</html>
"""

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Written Project Report HTML to: {HTML_PATH}")

cmd = [
    EDGE_PATH,
    "--headless=new",
    "--disable-gpu",
    "--no-pdf-header-footer",
    "--virtual-time-budget=4000",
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
    for i, p in enumerate(reader.pages):
        print(f"  Page {i+1} characters: {len(p.extract_text())}")
else:
    print("ERROR: Project Report PDF not generated!")
