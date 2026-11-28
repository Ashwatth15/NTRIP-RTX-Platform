# Major Project Report (Weeks 1–12)
### On
## DEVELOPMENT OF NTRIP CASTER, NTRIP CLIENT AND NTRIP SERVER ON WEB/MOBILE PLATFORM FOR RTK CORRECTION TRANSMISSION AND RECEPTION

**In partial fulfillment of requirements for the degree of**  
### BACHELOR OF TECHNOLOGY
#### IN COMPUTER SCIENCE AND ENGINEERING
#### (ARTIFICIAL INTELLIGENCE AND DATA SCIENCE)

**Submitted by:**  
- **ASHWATTH KUMBHKAR [23100BTCSAII14274]**  
- **AMAN GOUD [23100BTCSAII14265]**  
- **ASHUTOSH SENGAR [23100BTCSAII14273]**  

*Under the guidance and mentorship of*  
**PROF. JUHI SHRIVASTAVA**  
Assistant Professor & Project Mentor, Department of Artificial Intelligence and Data Science  

**SHRI VAISHNAV VIDYAPEETH VISHWAVIDYALAYA, INDORE**  
**SHRI VAISHNAV INSTITUTE OF INFORMATION TECHNOLOGY**  
**DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE**  
**Academic Session: 2026–2027**  

---

## DECLARATION
We hereby declare that the work which is being presented in the Major Project entitled **"Development of NTRIP Caster, NTRIP Client and NTRIP Server on Web/Mobile Platform for RTK Correction Transmission and Reception"** in partial fulfillment of the requirements for the award of the degree of Bachelor of Technology in Computer Science and Engineering with specialization in Artificial Intelligence and Data Science at Shri Vaishnav Institute of Information Technology, Shri Vaishnav Vidyapeeth Vishwavidyalaya, Indore, is an authentic record of our own work carried out during the academic session 2026–2027 under the supervision, guidance, and mentorship of **Prof. Juhi Shrivastava**, Assistant Professor, Department of Artificial Intelligence and Data Science. The matter embodied in this project report has not been submitted previously for the award of any other degree or diploma.

- **Ashwatth Kumbhkar [23100BTCSAII14274]**  
- **Aman Goud [23100BTCSAII14265]**  
- **Ashutosh Sengar [23100BTCSAII14273]**  

---

## 1. EXECUTIVE SUMMARY & 12-WEEK PHASE ALLOCATION
Centimeter-accurate Real-Time Kinematic (RTK) positioning is critical for autonomous robotics, precision agriculture, and surveying. This Major Project delivers an end-to-end, production-grade differential GNSS correction infrastructure operating on Python 3.13 Asyncio and React 18. The system comprises an asynchronous multi-client NTRIP Caster on port 2101, an autonomous NTRIP Ingestion Server supporting hardware serial UART (RS-232/USB) and synthetic simulation with automatic backoff reconnection, an authenticated NTRIP Client with rover positioning feedback, and a responsive web/mobile dashboard with real-time WebSockets and Leaflet GIS mapping.

### Phase-Wise & Week-Wise Engineering Schedule (Weeks 1–12)
- **Phase 1: Planning & Requirement Analysis (Weeks 1 – 2)**:
  - Week 1: Project Initiation, GitFlow & Jira Backlog Setup
  - Week 2: Functional Modeling & Formal UML Use Case Architecture
- **Phase 2: Object-Oriented Analysis (Weeks 3 – 4)**:
  - Week 3: Static Domain Modeling & SQLite WAL ER Schema
  - Week 4: Dynamic Concurrency & UML Activity Workflow
- **Phase 3: Object-Oriented Design (Weeks 5 – 7)**:
  - Week 5: Interaction Modeling (UML Sequence & WebSocket Sync)
  - Week 6: Detailed UML Class & Clean Architecture Packaging
  - Week 7: System Component & Physical Hardware Deployment
- **Phase 4: Implementation & CI/CD Integration (Weeks 8 – 10)**:
  - Week 8: Sprint 1 – Core Asyncio Caster (TCP 2101) & Basic Auth
  - Week 9: RTCM3 Frame Parser, CRC-24Q & Automated CI Pipeline
  - Week 10: Sprint 2 – React 18 SPA, WebSockets & Leaflet Map
- **Phase 5: Testing & Production Deployment (Weeks 11 – 12)**:
  - Week 11: Multi-Tier Quality Assurance & Pytest Test Pyramid
  - Week 12: Production Cloud & Hardware Deployment Handover

---

## WEEKS 1–12 ENGINEERING DELIVERABLES SUMMARY

| Week | Phase | Deliverable & Milestone | UML / Architecture Diagram |
| :---: | :---: | :--- | :--- |
| **W1** | Phase 1 | Project Initiation, GitFlow Branching & Jira Scrum Setup | Figure 1.1: Jira Scrum Board & Sprint 1 Backlog |
| **W2** | Phase 1 | Functional Modeling & Actor Permission Perimeter | Figure 2.1: UML Use Case Diagram (NTRIP Platform) |
| **W3** | Phase 2 | Static Domain Modeling & SQLite WAL Relational Schema | Figure 3.1: Complete Domain ER Schema |
| **W4** | Phase 2 | Dynamic Concurrency & Fork/Join Pipeline Modeling | Figure 4.1: UML Activity Diagram (Frame Ingestion) |
| **W5** | Phase 3 | Chronological Message Passing & WebSocket Throttling | Figure 5.1: UML Sequence Diagram (Live Sync) |
| **W6** | Phase 3 | SOLID Class Decomposition & Clean Layering | Figure 6.1: Detailed UML Class Diagram |
| **W7** | Phase 3 | Physical Hardware Mapping & Serial Port UART Config | Figure 7.1: UML Component & Deployment Topology |
| **W8** | Phase 4 | Asyncio TCP Port 2101 Caster & HTTP Basic Auth | Figure 8.1: GitFlow Branching Strategy |
| **W9** | Phase 4 | RTCM3 0xD3 Parser, 24-Bit Qualcomm CRC-24Q Table | Figure 9.1: Automated CI Quality Gate Pipeline |
| **W10** | Phase 4 | React 18 SPA, WebSockets & Interactive Leaflet Map | Figure 10.1: Full-Stack Data Lifecycle Flow |
| **W11** | Phase 5 | 8 Pytest Test Suites, Concurrency Verification (100% Pass) | Figure 11.1: Quality Assurance Testing Pyramid |
| **W12** | Phase 5 | Physical GNSS UART Testing, Security Hardening & Handover | Figure 12.1: Final Production Cloud Topology |

---

## CONCLUSION, FUTURE ENHANCEMENTS & REFERENCES
All twelve weekly engineering deliverables across Phases 1 through 5 have been systematically executed, verified through automated multi-tier test suites (achieving 100% test pass rate), and validated against physical and simulated GNSS hardware. The platform eliminates reliance on costly closed-source caster suites, ensures sub-100ms differential correction distribution, verifies 24-bit Qualcomm CRC-24Q parity integrity, and provides live WebSocket telemetry on an interactive Leaflet GIS map.
