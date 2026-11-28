# Project Report
### On
### A High-Precision Real-Time Kinematic (RTK) Differential Correction & Geospatial Telemetry Ecosystem
## DEVELOPMENT OF NTRIP CASTER, NTRIP CLIENT AND NTRIP SERVER ON WEB/MOBILE PLATFORM FOR RTK CORRECTION TRANSMISSION AND RECEPTION

**In partial fulfillment of requirements for the degree of**  
### BACHELOR OF TECHNOLOGY
#### IN COMPUTER SCIENCE & ENGINEERING
#### (ARTIFICIAL INTELLIGENCE AND DATA SCIENCE)

**Submitted by:**  
- **ASHWATTH KUMBHKAR [23100BTCSAII14274]**  
- **AMAN GOUD [23100BTCSAII14265]**  
- **ASHUTOSH SENGAR [23100BTCSAII14273]**  

*Under the guidance of*  
**PROF. JUHI SHRIVASTAVA**  
Assistant Professor, Department of AI & Data Science  

**SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE**  
**SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY**  
**DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE**  
**JUL-DEC-2026**  

---

## DECLARATION
We here declare that work which is being presented in the project entitled **"NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception"** in partial fulfillment of degree of Bachelor of Technology in Computer Science & Engineering with specialization in Artificial Intelligence and Data Science is an authentic record of our work carried out under the supervision and guidance of **Prof. Juhi Shrivastava** of Artificial Intelligence & Data Science. The matter embodied in this project has not been submitted for the award of any other degree.

- **Ashwatth Kumbhkar [23100BTCSAII14274]**  
- **Aman Goud [23100BTCSAII14265]**  
- **Ashutosh Sengar [23100BTCSAII14273]**  

---

## PROJECT APPROVAL SHEET
The following team has done the appropriate work related to the **"NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception"** in partial fulfillment for the award of Bachelor of Technology in Computer Science & Engineering with specialization in Artificial Intelligence and Data Science of "SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY" and is being submitted to SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE.

**Team:**  
- Ashwatth Kumbhkar (23100BTCSAII14274)  
- Aman Goud (23100BTCSAII14265)  
- Ashutosh Sengar (23100BTCSAII14273)  

**Internal Examiner:** ____________________  
**External Examiner:** ____________________  

---

## CERTIFICATE
This is to certify that **Ashwatth Kumbhkar**, **Aman Goud**, and **Ashutosh Sengar** working in a team have satisfactorily completed the project entitled **"NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception"** under the guidance of **Prof. Juhi Shrivastava** in the partial fulfillment of the degree of Bachelor of Technology in Computer Science & Engineering with specialization in Artificial Intelligence and Data Science awarded by SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY affiliated to SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE during the academic year **Jul-Dec-2026**.

- **Prof. Juhi Shrivastava** – Project Guide & Mentor, Department of AI & Data Science  
- **Mr. Amit Dangi** – Project Coordinator, SVIIT – SVVV, Indore  
- **Dr. Abhishek Singh Rathore** – Head of Department, Department of AI & Data Science  
- **Dr. Anand Rajavat** – Dean Academic & Director, SVIIT – SVVV, Indore  

---

## ACKNOWLEDGMENT
We are grateful to a number of persons for their advice and support during the time of completing our project work. First and foremost, our thanks go to **Prof. Juhi Shrivastava**, Project Guide and Mentor in the Department of Artificial Intelligence & Data Science, for providing us valuable support and necessary help whenever required. We also express gratitude towards **Dr. Abhishek Singh Rathore**, Head of Department, and **Dr. Anand Rajavat**, Dean Academic & Director, and **Mr. Amit Dangi**, Project Coordinator, for their continuous encouragement and institutional resources.

---

## ABSTRACT
Global Navigation Satellite Systems (GNSS) are fundamental to modern positioning, navigation, and timing infrastructure. However, standard standalone GNSS receivers are subject to atmospheric delays (ionospheric and tropospheric refraction), satellite orbital errors, and clock drifts, limiting positioning precision to several meters. Real-Time Kinematic (RTK) positioning overcomes these limitations by utilizing carrier-phase differential observations transmitted from a stationary reference base station to mobile rover receivers, achieving centimeter-level accuracy. Networked Transport of RTCM via Internet Protocol (NTRIP) is the international standard protocol (RTCM 10410.1) for disseminating these high-precision differential GNSS corrections over wireless IP networks.

This report details the design, implementation, and empirical verification of an end-to-end, production-grade **"NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception"**. Built on modern asynchronous Python (Asyncio, FastAPI) and a responsive React 18 Single Page Application with WebSockets and Leaflet geospatial mapping, the system replaces costly proprietary closed-source broadcaster suites with an open, high-concurrency architecture.

The platform features an asynchronous multi-client NTRIP Caster operating on port 2101, an autonomous NTRIP Server ingesting raw RTCM3 corrections from physical GNSS serial UART receivers or synthetic simulators with automatic backoff reconnection, and an authenticated NTRIP Client with rover positioning feedback. By integrating streaming 0xD3 preamble synchronization, 24-bit Qualcomm CRC-24Q parity validation, non-blocking asyncio ring buffers, and Write-Ahead Logged (WAL) SQLite persistence, the proposed system delivers sub-100ms distribution latency, eliminating proprietary vendor lock-in and providing a complete, hardware-ready platform for precision surveying, robotics, and agriculture.

---

## TABLE OF CONTENTS
- **Chapter 1 – Introduction**: 1.1 Introduction, 1.2 Problem Statement, 1.3 Need for the Proper System, 1.4 Objectives, 1.5 Modules of the System, 1.6 Scope
- **Chapter 2 – Literature Survey**: 2.1 Existing System, 2.2 Proposed System, 2.3 Feasibility Study
- **Chapter 3 – Requirements Analysis**: 3.1 Method Used, 3.2 Data Requirements, 3.3 Functional Requirements, 3.4 Non-Functional Requirements, 3.5 System Specifications
- **Chapter 4 – Design**: 4.1 SRS Glossary & Use Case Model, 4.2 Conceptual Class Diagram, 4.3 Activity Diagram, 4.4 Data Flow Diagram (Level 1), 4.5 Database Design (ER Diagram)
- **Chapter 5 – System Modeling**: 5.1 Detailed Class Diagram, 5.2 Interaction Diagrams (Sequence & Collaboration), 5.3 State Diagram, 5.4 Testing & QA Summary, 5.5 Object Diagram
- **Chapter 6 – Conclusion & Future Work**: 6.1 Limitations, 6.2 Challenges Faced, 6.3 Future Enhancements
- **Chapter 7 – Bibliography & References**: 7.1 Geodetic Standards, 7.2 Books, 7.3 Infrastructure Docs, 7.4 System Snapshots
