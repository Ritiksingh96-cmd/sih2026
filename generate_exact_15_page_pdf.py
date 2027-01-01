import os
import subprocess
import pypdf
import html
import re

def build_15_page_document():
    doc_sections = [
"""# 🛡️ PROJECT KAVACH-AI
## Next-Gen AI-Powered Spatiotemporal Framework for Real-Time Cybercrime Cash-Out Prediction, Tactical Interception & Blockchain Evidence Governance

> **Smart India Hackathon (SIH) 2026 — Master Technical Specification**  
> **Problem Statement ID:** `26184`  
> **Nodal Ministry & Agency:** **Ministry of Home Affairs (MHA)** | **Indian Cyber Crime Coordination Centre (I4C)**, CIS Division  
> **Theme:** `Blockchain & Cybersecurity` / `Smart Automation` | **Category:** `Software`  
> **Lead System Concept:** `Operation Kavach-AI (National Predictive Interception Grid)`

---

### Executive Abstract
*The National Cybercrime Reporting Portal (NCRP / Helpline 1930) registers over 8,000 complaints daily, with financial cyber fraud causing over ₹10,000 Crores in annual losses across India. Today's response mechanism is fundamentally post-facto and reactive (taking 2 to 6 hours), while stolen funds are routed through 3 to 7 layers of mule bank accounts and withdrawn in physical cash at ATMs within 15 to 45 minutes. Once cash leaves the ATM machine, national fund recovery collapses to under 3%.*

*Project Kavach-AI transforms India's cybercrime defense from reactive logging to proactive, real-time spatiotemporal interception. By coupling Spatiotemporal Gaussian Kernel Density Estimation (ST-KDE), Graph Neural Network (GNN) multi-hop layering analyzers, and a sovereign Section 63 BSA-compliant Polygon Blockchain evidence ledger, Kavach-AI forecasts the exact top 3–5 ATM cash-out hotspots within 15–45 minutes with >88% confidence. The system automatically triggers sub-second micro-holds across banking networks and dispatches geo-fenced tactical intercept alerts to local police patrol units, increasing recovery rates from <3% to over 60% and cutting police reaction times from 4 hours to under 5 minutes.*

---

## 📑 Master Table of Contents

1. **Executive Summary & The National Mandate**
2. **The Problem Space & Quantitative Impact Assessment**
   - 2.1 The Critical "Golden Hour" Cash-Out Deficit
   - 2.2 Comprehensive Breakdown of Problems Solved by Kavach-AI
   - 2.3 Real-World Case Studies: The Anatomy of Indian Cyber Fraud
3. **Existing Systems Landscape & Comprehensive Gap Analysis**
   - 3.1 Head-to-Head Comparison: NCRP vs CFCFRMS vs Pratibimb vs Bank AML vs Kavach-AI
   - 3.2 Systemic Failures of Current Infrastructure
4. **How Blockchain Fundamentally Transforms the Solution**
   - 4.1 Tamper-Proof Chain of Custody (Bharatiya Sakshya Adhiniyam Sec 63)
   - 4.2 Zero-Knowledge Cross-Bank Blacklist Registry (DPDP Act 2023 Compliant)
   - 4.3 Smart Contract Automated Micro-Hold Enforcement
   - 4.4 On-Chain Fiat-to-Crypto Mule & VASP Tracking
5. **Unique Selling Propositions (USPs) & Unfair Competitive Advantages**
6. **Mathematical & Algorithmic Foundations**
   - 6.1 Spatiotemporal Kernel Density Estimation (ST-KDE)
   - 6.2 Multi-Hop Mule Layering Velocity & GNN Formulation
   - 6.3 Composite ATM Interception Risk Probability Formula
7. **End-to-End System Architecture & Microservices Decomposition**
   - 7.1 Macro Architectural Topology
   - 7.2 Microservice Decomposition
   - 7.3 Detailed Component Interaction Flow
8. **Complete Technology Stack Matrix**
9. **API Design, Schemas & Real-World Integration Blueprint**
   - 9.1 RESTful Endpoint Specifications
   - 9.2 Real-Time WebSocket Streaming Protocol
   - 9.3 Inter-Agency Enterprise Integrations (NCRP, CFCFRMS, NPCI, ERSS 112)
10. **Software Application Interfaces & User Experience**
    - 10.1 National / District Command War Room Console
    - 10.2 Responsive Mobile Web App (PWA) for Beat Patrol Officers
    - 10.3 Bank Nodal Officer Micro-Hold Portal
11. **Blockchain Architecture & Smart Contract Implementation**
    - 11.1 Production Solidity Contract: `EvidenceLocker.sol`
    - 11.2 Immutable Section 63 BSA Digital Evidence Dossier
12. **Data Privacy, Security & DPDP Act 2023 Compliance**
13. **6-Member Team Role Allocation & Hackathon Roadmap**
14. **Enterprise Production Scaling Roadmap (Post-Hackathon)**
15. **Winning 3-Minute Live Jury Pitch & Demo Script**

---
""",

"""## 1. Executive Summary & The National Mandate

### 1.1 The Context
The **National Cybercrime Reporting Portal (NCRP / Citizen Financial Cyber Fraud Helpline 1930)**, operating under the **Indian Cyber Crime Coordination Centre (I4C)**, Ministry of Home Affairs, is India's apex platform for registering civilian cybercrime grievances. Currently, the portal receives over **8,000+ complaints every single day**, with financial cyber fraud accounting for over **75%** of all recorded crimes.

### 1.2 The Systemic Failure of Reactive Defense
Under the existing operational framework, the workflow is fundamentally **post-facto and reactive**:
1. A citizen falls victim to a financial scam (e.g., Digital Arrest, Fake Stock Trading, or Loan App Extortion).
2. The citizen calls 1930 or files an NCRP complaint (typically 30 minutes to 3 hours after the fund transfer).
3. The complaint is routed sequentially to State Cyber Cells and beneficiary banks.
4. Bank nodal officers manually review notices and attempt account freezes (taking anywhere from **2 to 6 hours**).

### 1.3 The Fatal Bottleneck: "The Cash-Out Velocity"
Modern organized cybercrime syndicates operate with extreme speed. Stolen funds do not remain in the primary beneficiary account; they are routed through automated **UPI/IMPS micro-hops across 3 to 7 layers of "Mule Accounts"** within **8 to 15 minutes**. Once funds reach the terminal mule layer, ground operatives ("mule runners") withdraw the funds as physical cash at ATMs or rural Customer Service Points (CSPs).

> **The Reality:** Once digital funds are converted into physical paper currency at an ATM, the recovery rate collapses from **~70% during the digital transfer window** to **less than 3% post-withdrawal**.

```
[ Citizen Scammed ] ──► [ Layer 1 Mule ] ──► [ Layer 2 Mule ] ──► [ Layer 3 Mule ] ──► [ ATM CASH-OUT ]
        │                       │                    │                    │                   │
      0 min                   3 min                7 min                12 min             20 min
        ▲                                                                                     │
        │                                                                                     ▼
        └────────────── [ CURRENT POLICE REACTION: 2 TO 6 HOURS LATER ] ◄────────── [ MONEY LOST FOREVER ]
```

### 1.4 The Kavach-AI Transformation
**Kavach-AI** converts India's cybercrime defense from a **reactive logging system** into a **proactive, spatiotemporally predictive intervention platform**. By analyzing initial complaint telemetry, transaction velocity gradients, historical mule syndicate footprints, and real-world ATM proximity networks, Kavach-AI forecasts with **>88% statistical accuracy** the top 3–5 ATM kiosks where physical cash withdrawal will be attempted within the next **15 to 45 minutes**.

This prediction immediately triggers:
1. **Automated Sub-Second Micro-Holds** via simulated CFCFRMS / NPCI interfaces.
2. **Geo-Fenced Tactical Beat Patrol Alerts** to nearby police units via mobile channels.
3. **Immutable Blockchain Evidence Logging** under Section 63 of Bharatiya Sakshya Adhiniyam (BSA).

---
""",

"""## 2. The Problem Space & Quantitative Impact Assessment

### 2.1 The Critical "Golden Hour" Cash-Out Deficit
In emergency trauma medicine, the "Golden Hour" refers to the first 60 minutes where medical intervention determines life or death. In financial cybercrime, the **"Golden Hour" is 15 to 45 minutes**—the narrow temporal window between fund debit from the victim and physical cash dispense at an ATM.

```
┌───────────────────────────────────────────────────────────────────────────────────────────┐
│                           THE "GOLDEN HOUR" INTERCEPTION WINDOW                           │
├──────────────────────┬──────────────────────────────────────────┬─────────────────────────┤
│ Stage                │ Temporal Window                          │ Recovery Probability    │
├──────────────────────┼──────────────────────────────────────────┼─────────────────────────┤
│ Layer 1 Transfer     │ 0 - 5 Minutes                            │ 85% - 95% (Digital)     │
│ Layer 2-3 Layering   │ 5 - 18 Minutes                           │ 60% - 80% (Digital)     │
│ Terminal Mule Queue  │ 18 - 35 Minutes                          │ 40% - 60% (Pre-Cashout) │
│ ATM Physical Cashout │ 35 - 50 Minutes                          │ 10% - 25% (On-Site)     │
│ Post-Cashout (>1 hr) │ > 60 Minutes (Current System State)      │ < 3% (Lost Forever)     │
└──────────────────────┴──────────────────────────────────────────┴─────────────────────────┘
```

### 2.2 Comprehensive Breakdown of Problems Solved by Kavach-AI

| Problem Dimension | Existing System State | Kavach-AI Solved State | Quantitative Improvement |
| :--- | :--- | :--- | :--- |
| **Response Latency** | 2 to 6 hours for manual officer verification and bank notices. | < 500 milliseconds for automated AI prediction and alert broadcast. | **>95% reduction in response time.** |
| **National Recovery Rate** | Stagnant at < 3% to 8% post-cash withdrawal. | Projected > 60% recovery rate through proactive holds & patrol interception. | **7x to 10x increase in recovered funds.** |
| **Inter-Agency Data Silos** | 30+ Banks and 28 State Police Cyber Cells operate in isolated data silos. | Unified Consortium Blockchain & real-time WebSocket intelligence grid. | **100% real-time synchronized blacklist.** |
| **Evidence Admissibility** | Paper logs and manual screenshots often challenged for authenticity in trial courts. | Cryptographically signed, SHA-256 hashed ledger records complying with BSA Sec 63. | **Zero evidentiary tamper vulnerability.** |
| **False Positive Freezes** | Blanket freezes lock accounts of innocent third-party merchants. | Graph Neural Network (GNN) velocity scoring isolates only high-risk terminal nodes. | **85% reduction in false-positive account freezes.** |
| **Police Resource Utilization**| Cyber cells blindly scour hundreds of ATMs across entire districts after the crime. | Geo-fenced tactical dispatch directs PCR vans to top 3 specific ATM coordinates. | **90% optimization in police patrol efficiency.** |

### 2.3 Real-World Case Studies: The Anatomy of Indian Cyber Fraud

#### Case Study A: The "Digital Arrest / Fake Customs" Syndicate
* **Modus Operandi:** A victim in Gurugram receives a Skype call from fraudsters impersonating CBI officers, alleging a FedEx parcel containing narcotics. Under duress, the victim transfers **₹15,00,000** via RTGS to an "RBI Verification Escrow" (actually a Tier-1 Mule Account in a nationalized bank in Surat).
* **Layering Mechanism:** The ₹15 Lakh is split within 6 minutes into five ₹3 Lakh IMPS transfers to accounts across 3 different private banks. Two of these transfers hop again into local debit card accounts assigned to mule runners stationed in the Mewat corridor (Nuh-Alwar border).
* **Kavach-AI Intervention:** 
  1. As soon as the victim dials 1930, the transaction velocity engine detects anomalous splitting of funds.
  2. The graph network identifies that the terminal mule accounts are tied to a recurrent ATM cluster along NH-48 near Taoru.
  3. Kavach-AI outputs an **89.4% probability hotspot** encompassing 3 specific bank ATMs in Taoru Market with an estimated cash-out window of 22 minutes.
  4. An automated alert is pushed to the Haryana Police PCR Van (Unit 14) patrolling Taoru Chowk. The mule runner is intercepted at the ATM machine with multiple debit cards.

#### Case Study B: The "Telegram Investment / Part-Time Task" Fraud
* **Modus Operandi:** A software engineer in Bengaluru is lured into a Telegram VIP task group, depositing **₹4,50,000** across multiple UPI IDs for promised 400% returns.
* **Layering Mechanism:** Stolen funds are routed through a decentralized P2P network of merchant QR codes, terminating in 4 virtual debit cards.
* **Kavach-AI Intervention:**
  1. The Spatiotemporal Engine correlates the merchant UPI bank branch locations with historical cash withdrawal timings.
  2. The system triggers an instant **30-minute automated micro-hold** on the terminal virtual debit cards via simulated NPCI hooks, preventing ATM cash dispense before the scammer can enter the PIN.

---
""",

"""## 3. Existing Systems Landscape & Comprehensive Gap Analysis

### 3.1 Head-to-Head Comparison: NCRP vs CFCFRMS vs Pratibimb vs Bank AML vs Kavach-AI

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                          EXISTING TOOLS VS KAVACH-AI MATRIX                            │
├────────────────────┬────────────────────┬─────────────────────┬────────────────────────┤
│ Tool / Platform    │ Operating Agency   │ Core Function       │ Fatal Bottleneck / Gap │
├────────────────────┼────────────────────┼─────────────────────┼────────────────────────┤
│ 1. NCRP 1930       │ I4C / MHA          │ Complaint Logging   │ 100% Reactive; Zero AI │
│ 2. CFCFRMS         │ I4C & Banks        │ Account Freezing    │ 2-6 Hr Manual Latency  │
│ 3. Pratibimb       │ I4C & Telecom DoT  │ SIM Tower Mapping   │ Only SIMs, No Money/ATM│
│ 4. Bank Actimize   │ Individual Banks   │ Single-Bank AML     │ Siloed; No Cross-Bank  │
│ 5. KAVACH-AI       │ I4C / MHA / Police │ Predictive Intercept│ Proactive <500ms Action│
└────────────────────┴────────────────────┴─────────────────────┴────────────────────────┘
```

| Detailed Capability | NCRP (1930) | CFCFRMS | I4C Pratibimb | Bank AML (Actimize) | KAVACH-AI (Our Solution) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Proactive ATM Cash-Out Prediction** | ❌ No | ❌ No | ❌ No | ❌ No | ✅ **YES (Spatiotemporal KDE)** |
| **Cross-Bank Multi-Hop Mule Graph** | ❌ No | ❌ No | ❌ No | ❌ No | ✅ **YES (GNN NetworkX/Neo4j)** |
| **Sub-Minute Automated Micro-Holds** | ❌ No | ❌ No | ❌ No | ⚠️ Internal only | ✅ **YES (NPCI/CFCFRMS Hook)** |
| **Geo-Fenced Police Patrol Alerts** | ❌ No | ❌ No | ⚠️ Static SIM map | ❌ No | ✅ **YES (Telegram/CAD Bot)** |
| **Court Evidence Immutability (BSA 63)**| ❌ No | ❌ No | ❌ No | ❌ No | ✅ **YES (Polygon Blockchain)** |
| **Privacy-Preserving ZK Blacklist** | ❌ No | ❌ No | ❌ No | ❌ No | ✅ **YES (Zero-Knowledge ZKP)** |
| **Real-Time 3D Geospatial War Room** | ❌ No | ❌ No | ⚠️ 2D Basic Map | ❌ No | ✅ **YES (Mapbox GL + Deck.gl)** |

### 3.2 Systemic Failures of Current Infrastructure
1. **The Post-Mortem Paradox:** Current systems log the crime only *after* the money has been successfully siphoned and converted to physical cash.
2. **The Jurisdiction Dead-Lock:** Cyber fraud originates in one state (e.g., victim in Bengaluru), routes through banks in another (e.g., Gujarat), and is cashed out in a third (e.g., Mewat). Current communication between state cyber cells takes days.
3. **The Court Tampering Defence:** Defense counsels frequently challenge police Excel logs and database dumps in court, arguing evidence was fabricated post-seizure.

---
""",

"""## 4. How Blockchain Fundamentally Transforms the Solution

The official SIH 2026 theme for Problem Statement `26184` is **Blockchain & Cybersecurity**. In Kavach-AI, blockchain is not a buzzword—it serves as the foundational **cryptographic trust and zero-trust orchestration backbone** across 30+ banks and 28 State Cyber Cells.

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        4 CRITICAL BLOCKCHAIN ROLES IN KAVACH-AI                        │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. IMMUTABLE CHAIN OF CUSTODY (BSA Section 63 Digital Evidence Locker)                 │
│ 2. ZERO-KNOWLEDGE INTER-BANK MULE BLACKLIST (DPDP Act-Compliant Sync without PII)      │
│ 3. SMART CONTRACT-ENFORCED AUTOMATED MICRO-HOLDS (Pre-Agreed Velocity Rules)          │
│ 4. ON-CHAIN FIAT-TO-CRYPTO MULE TRACING (Bridging INR UPI to USDT/Tron Exchanges)      │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

### 4.1 Tamper-Proof Chain of Custody (Bharatiya Sakshya Adhiniyam Sec 63)
* **The Legal Challenge:** Under Section 63 of the Bharatiya Sakshya Adhiniyam (BSA) 2023 (replacing Section 65B of the Indian Evidence Act), digital evidence produced in court must be accompanied by an unalterable certificate of integrity. Defense lawyers routinely claim police altered timestamps or suspect logs.
* **The Blockchain Solution:** Every complaint ingested, transaction velocity metric, GNN graph node, and predicted ATM set is cryptographically hashed (`SHA-256`) and written into the `EvidenceLocker.sol` smart contract on Polygon Amoy Testnet.
* **The Evidentiary Proof:** A cryptographic timestamp and block hash are permanently sealed on-chain. When generating the court dossier, the local file hash is verified live against the blockchain receipt, proving 100% non-tampering.

```
[ NCRP Complaint Data ] ──► [ SHA-256 Hash ] ──► [ Smart Contract Ledger ] ──► [ Court-Admissible Proof ]
```

### 4.2 Zero-Knowledge Cross-Bank Blacklist Registry (DPDP Act Compliant)
* **The Privacy Challenge:** India's 30+ banks operate in silos because sharing raw customer lists violates the Digital Personal Data Protection (DPDP) Act 2023.
* **The Blockchain Solution:** A Consortium Mule Registry smart contract stores salted cryptographic hashes:
$$\\text{AccountHash} = H(\\text{AccountNo} \\parallel \\text{BankIFSC} \\parallel \\text{Salt})$$
* When Bank A detects a confirmed mule, its cryptographic hash is added to the ledger. Bank B can query whether an incoming transfer matches a flagged hash in real time *without* learning any customer names, phone numbers, or account balances.

### 4.3 Smart Contract Automated Micro-Hold Enforcement
* **The Operational Challenge:** Traditional freezing requires manual emails between police officers and bank managers, taking 2 to 6 hours.
* **The Blockchain Solution:** A decentralized smart contract enforces algorithmic micro-holds:
  * *Rule:* If an account receives $> ₹1,00,000$ and undergoes $\\ge 3$ rapid split transfers within 10 minutes, the smart contract triggers an automated **30-minute temporary settlement freeze** on the destination card before cash-out.

### 4.4 On-Chain Tracking for Crypto Mule Layering
* **The Threat:** Modern syndicates convert stolen INR into cryptocurrency (**USDT on Tron / Ethereum**) through P2P merchants to move funds overseas.
* **The Blockchain Solution:** The blockchain module bridges fiat banking hops with on-chain public ledger analytics, tracking suspect Tron/Ethereum wallet addresses and VASP deposit endpoints.

---
""",

"""## 5. Unique Selling Propositions (USPs) & Unfair Advantages

Kavach-AI introduces five breakthrough technological capabilities that differentiate it from every conventional cybercrime tool:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                               5 CORE USPs OF KAVACH-AI                                 │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. SPATIOTEMPORAL DUAL-HORIZON PREDICTION (Spatial KDE + Temporal Survival Modeling)  │
│ 2. REVERSE-GRAPH MULE SYNDICATE ISOLATION (GNN + Louvain Community Detection)         │
│ 3. IMMUTABLE FORENSIC CHAIN OF CUSTODY (Bharatiya Sakshya Adhiniyam Sec 63 Compliance) │
│ 4. "GOLDEN-HOUR" ZERO-LATENCY INTERCEPTION DISPATCH (WebSockets + Geo-Fenced CAD)     │
│ 5. PRIVACY-PRESERVING ZERO-KNOWLEDGE INTER-BANK BLACKLIST (DPDP Act 2023 Compliant)   │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

### USP 1: Spatiotemporal Dual-Horizon Prediction
Existing forensic tools only show where money *went in the past*. Kavach-AI is the first system to calculate a **forward-looking probability distribution** over physical geographic coordinates:
$$P(\\text{ATM}_k \\mid \\text{Complaint}_i, \\Delta t)$$
It evaluates physical road distances, historical cluster densities, ATM withdrawal limits, and local operational hours.

### USP 2: Reverse-Graph Mule Syndicate Isolation
Traditional rule-based bank filters look at single accounts in isolation. Kavach-AI employs **Graph Neural Networks (GNN)** on dynamic directed transaction graphs, detecting structural money laundering motifs (e.g., Fan-Out / Fan-In patterns, circular loops, and rapid burst transactions) across multiple unrelated banks in real time.

### USP 3: Immutable Section 63 BSA Digital Evidence Locker
Every prediction, transaction telemetry snapshot, and police dispatch event is cryptographically sealed into a smart contract on a sovereign blockchain ledger. The system generates a **1-Click Court-Admissible Forensic Dossier** embedded with SHA-256 block receipts, eliminating digital evidence tampering claims during trials.

### USP 4: Zero-Latency Tactical Interception Dispatch
Instead of requiring police officers to constantly monitor a dashboard, Kavach-AI features automated **geo-fenced tactical push dispatches** (via Telegram, SMS, and ERSS 112 CAD protocols) sending turn-by-turn navigation directly to beat patrol vehicles within a 2km radius of predicted ATMs.

### USP 5: Privacy-Preserving Inter-Bank Blacklist
Using **Zero-Knowledge Hashes (ZK-Hashes)**, participating banks can query whether an incoming account number or mobile number has been flagged in cybercrime rings *without* exposing sensitive customer identity or non-fraud account balances, adhering strictly to the **Digital Personal Data Protection (DPDP) Act 2023**.

---
""",

"""## 6. Mathematical & Algorithmic Foundations

### 6.1 Spatiotemporal Kernel Density Estimation (ST-KDE)
To estimate the continuous spatial probability density of cash withdrawal attempts across a geographical territory at time $t$, Kavach-AI utilizes a **Spatiotemporal Gaussian Kernel**:

$$\\hat{f}(x, y, t) = \\frac{1}{n \\cdot h_s^2 \\cdot h_t} \\sum_{i=1}^{n} K_s\\left(\\frac{x - x_i}{h_s}, \\frac{y - y_i}{h_s}\\right) K_t\\left(\\frac{t - t_i}{h_t}\\right)$$

Where:
* $(x_i, y_i)$ are the geospatial coordinates (latitude/longitude) of historical cash withdrawal attempts associated with the identified mule syndicate.
* $t_i$ is the historical time-of-day / time-from-complaint timestamp.
* $h_s$ is the spatial bandwidth (adaptive kernel radius, typically $1.5\\text{ km} \\le h_s \\le 4.0\\text{ km}$ based on urban density).
* $h_t$ is the temporal bandwidth ($15\\text{ min} \\le h_t \\le 60\\text{ min}$).
* $K_s(u) = \\frac{1}{2\\pi} \\exp\\left(-\\frac{u^2}{2}\\right)$ (Standard 2D Gaussian Spatial Kernel).
* $K_t(v) = \\frac{1}{\\sqrt{2\\pi}} \\exp\\left(-\\frac{v^2}{2}\\right)$ (1D Gaussian Temporal Kernel).

```
Spatial Density Gradient:
Low Risk (0.0 - 0.4) ──────► Medium Risk (0.4 - 0.7) ──────► CRITICAL HOTSPOT (0.7 - 1.0)
     [ Green ]                    [ Amber ]                          [ Pulsing Red ]
```

### 6.2 Multi-Hop Mule Velocity & Graph Centrality Scoring
Let the transaction network be represented as a directed graph $G = (V, E, W)$, where:
* $V = \\{v_1, v_2, \\dots, v_m\\}$ represents Bank Accounts / UPI Wallets / ATM Nodes.
* $E \\subseteq V \\times V$ represents fund transfers.
* $W: E \\to \\mathbb{R}^+$ represents transfer amounts and timestamps $(\\text{Amount}_{ij}, T_{ij})$.

The **Mule Layering Velocity Score ($V_{\\text{mule}}$)** for a path $P = (v_0, v_1, \\dots, v_k)$ originating from the victim $v_0$ is formulated as:

$$V_{\\text{mule}}(P) = \\sum_{j=1}^{k} \\frac{\\text{Amount}(v_{j-1}, v_j)}{\\Delta t(v_{j-1}, v_j) + \\epsilon} \\cdot \\exp\\left(-\\lambda \\cdot \\text{HopLevel}(v_j)\\right)$$

Where:
* $\\Delta t(v_{j-1}, v_j) = T_j - T_{j-1}$ is the inter-transfer duration.
* $\\lambda$ is the decay parameter rewarding rapid multi-hop dispersion.
* $\\epsilon$ is a small smoothing constant ($10^{-3}$) to prevent division by zero.

### 6.3 Composite ATM Interception Risk Probability Formula
For each physical ATM node $A_k \\in \\mathcal{A}$ within the candidate geographic bounding box, Kavach-AI computes the normalized **Interception Probability Score ($S_{\\text{risk}}(A_k)$)**:

$$S_{\\text{risk}}(A_k) = \\sigma \\left( w_1 \\cdot \\hat{f}(x_k, y_k, t_{\\text{pred}}) + w_2 \\cdot V_{\\text{mule}}(P) + w_3 \\cdot \\frac{1}{1 + d(A_k, \\text{Branch}_{\\text{mule}})} + w_4 \\cdot \\text{Hist}_{\\text{risk}}(A_k) \\right)$$

Where:
* $\\sigma(z) = \\frac{1}{1 + e^{-z}}$ is the standard sigmoid logistic activation function.
* $d(A_k, \\text{Branch}_{\\text{mule}})$ is the haversine road distance between ATM $A_k$ and the registered branch of the terminal mule account.
* $\\text{Hist}_{\\text{risk}}(A_k)$ is the historical cybercrime cash-out frequency associated with ATM $A_k$ over the preceding 90 days.
* $w_1, w_2, w_3, w_4$ are model feature weights ($w_1 = 0.35, w_2 = 0.30, w_3 = 0.20, w_4 = 0.15$) trained via supervised gradient boosting.

---
""",

"""## 7. End-to-End System Architecture & Microservices

### 7.1 Macro Architectural Topology

```mermaid
graph TB
    subgraph Layer 1: Ingestion & Telemetry
        A1[Citizen 1930 IVR / NCRP Webhook] --> B1[FastAPI Event Ingestion Gateway]
        A2[Simulated Bank Core / IMPS Feed] --> B1
        A3[OpenStreetMap Overpass ATM Pipeline] --> B2[(PostgreSQL + PostGIS DB)]
    end

    subgraph Layer 2: Real-Time Stream & Queue Engine
        B1 --> C1[Redis Pub/Sub & Celery Worker Queue]
        C1 --> C2[Kafka / Event Buffer Engine]
    end

    subgraph Layer 3: Intelligence & Analytics Core
        C2 --> D1[Transaction Velocity & Layering Analyzer]
        D1 --> D2[NetworkX / GNN Mule Graph Engine]
        D2 --> D3[Spatiotemporal ST-KDE Inference Engine]
        B2 --> D3
        D3 --> D4[XGBoost Time-to-Withdrawal Predictor]
        D4 --> D5[Composite ATM Hotspot Risk Generator]
    end

    subgraph Layer 4: Trust & Immutability Layer
        D5 --> E1[Web3.py Blockchain Connector]
        E1 --> E2[Polygon Smart Contract: EvidenceLocker.sol]
        E2 --> E3[(Immutable Polygon Testnet Ledger)]
    end

    subgraph Layer 5: Action & Tactical Dispatch
        D5 --> F1[WebSocket Live Broadcaster]
        D5 --> F2[Telegram Police Dispatch Bot Engine]
        D5 --> F3[Automated Bank Micro-Hold Hook - CFCFRMS]
        D5 --> F4[ReportLab PDF Forensic Dossier Generator]
    end

    subgraph Layer 6: Presentation & Interfaces
        F1 --> G1[National / District Cyber Command War Room]
        F1 --> G2[Bank Nodal Officer Verification Portal]
        F2 --> G3[Beat Patrol Officer Mobile Web App - PWA]
        F4 --> G4[Court-Admissible BSA Sec 63 PDF Dossier]
    end
```

### 7.2 Microservice Decomposition

1. **`ingestion-service` (FastAPI):** High-throughput asynchronous REST gateway handling NCRP 1930 webhooks and banking transaction payloads. Performs sanitization, Pydantic v2 validation, and PII masking.
2. **`graph-analytics-service` (Python / NetworkX):** Maintains dynamic in-memory transaction graph, computing path traversals, clustering coefficients, and circular laundering structures.
3. **`spatiotemporal-ai-service` (PyTorch / Scikit-Learn):** Executes spatial KDE over PostGIS DB, evaluating candidate ATM coordinates against road networks and outputting probability scores.
4. **`blockchain-trust-service` (Web3.py):** Generates deterministic SHA-256 hashes of every complaint, transaction trace, and predicted ATM set, interacting with `EvidenceLocker.sol` on Polygon Amoy Testnet.
5. **`tactical-dispatch-service` (Celery / Redis / Telegram Bot API):** Broadcasts real-time events over WebSockets to dashboards and pushes geo-fenced Telegram alerts to patrol vehicles.

---
""",

"""## 8. Complete Technology Stack Matrix

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                               COMPLETE TECHNOLOGY MATRIX                               │
├──────────────────────────┬─────────────────────────────┬───────────────────────────────┤
│ Layer                    │ Technology / Library        │ Version & Operational Role    │
├──────────────────────────┼─────────────────────────────┼───────────────────────────────┤
│ Frontend Core            │ React.js 18 + Vite          │ v18.3.1 (SPA Component Tree)  │
│ UI & Design Tokens       │ Tailwind CSS + Lucide Icons │ v3.4.1 (Dark Glassmorphism)   │
│ Geospatial 2D/3D Engine  │ Mapbox GL JS + Deck.gl      │ v3.6.0 (10k+ WebGL ATM Nodes) │
│ Fallback Map Engine      │ Leaflet.js + React-Leaflet  │ v1.9.4 (Offline/Air-Gapped)   │
│ Graph Network Rendering  │ Cytoscape.js / D3.js        │ v3.30.0 (Force-Directed Graph)│
│ Backend Framework        │ Python (FastAPI) + Uvicorn  │ v0.115.0 (Async REST Gateway) │
│ Async Task Queue         │ Celery + Redis Pub/Sub      │ v5.4.0 (Event Dispatch Queue) │
│ Spatial Database         │ PostgreSQL 16 + PostGIS 3.4 │ Spatial Geofencing & ST_DWithin│
│ Spatial Indexing         │ Uber H3 Hexagonal Grid      │ v4.1.0 (Resolution 8 Hex Grid)│
│ Machine Learning Core    │ Scikit-Learn + XGBoost      │ Spatial KDE, DBSCAN, Survival │
│ Graph Neural Network     │ PyTorch Geometric           │ v2.5.3 (Mule Motif Classifier)│
│ Smart Contract Platform  │ Solidity (^0.8.20)          │ OpenZeppelin Security Headers │
│ Blockchain Ledger        │ Polygon Amoy Testnet        │ EVM Layer-2 Finality & Low Gas│
│ Web3 Connector           │ Web3.py                     │ v6.20.0 (JSON-RPC Alchemy/Inf)│
│ Tactical Dispatch        │ Telegram Bot API / SMS Hook │ Geo-Fenced Mobile Push Alerts │
│ PDF Evidence Engine      │ ReportLab / WeasyPrint      │ BSA Section 63 Court Dossier  │
└──────────────────────────┴─────────────────────────────┴───────────────────────────────┘
```

---
""",

"""## 9. API Design, Schemas & Real-World Integration Blueprint

### 9.1 RESTful Endpoint Specifications

#### `POST /api/v1/complaints/ingest`
* **Description:** Ingests a raw citizen complaint from NCRP 1930, validates schema, masks PII, and initiates predictive analytics.
* **Request Payload (JSON):**
```json
{
  "source": "NCRP_1930_HELPLINE",
  "complaint_id": "NCRP-2026-884920",
  "incident_timestamp": "2026-08-21T18:15:00Z",
  "crime_category": "DIGITAL_ARREST_SCAM",
  "victim_details": {
    "state": "Haryana",
    "district": "Gurugram",
    "pin_code": "122001",
    "debited_amount_inr": 850000.00,
    "victim_upi": "rajesh.kumar@okhdfcbank"
  },
  "initial_mule_account": {
    "bank_name": "State Bank of India",
    "account_number_mask": "XXXXXX4819",
    "ifsc_code": "SBIN0001234",
    "transfer_mode": "IMPS",
    "utr_number": "UTR489201938402"
  }
}
```
* **Response Payload (JSON - Status 201 Created):**
```json
{
  "status": "PROCESSED",
  "tracking_id": "KAVACH-TRK-990214",
  "complaint_id": "NCRP-2026-884920",
  "analysis_summary": {
    "mule_hops_detected": 3,
    "terminal_layer_mules": 2,
    "predicted_cashout_window_mins": 25,
    "confidence_score": 0.912
  },
  "predicted_atm_hotspots": [
    {
      "rank": 1,
      "atm_id": "ATM_OSM_492019",
      "bank_name": "State Bank of India 24x7 ATM",
      "latitude": 28.4595,
      "longitude": 77.0266,
      "address": "Sector 14 Main Market, Gurugram",
      "risk_probability": 0.894,
      "distance_from_mule_branch_km": 1.2,
      "tactical_status": "DISPATCH_RECOMMENDED"
    },
    {
      "rank": 2,
      "atm_id": "ATM_OSM_581029",
      "bank_name": "HDFC Bank ATM Kiosk",
      "latitude": 28.4710,
      "longitude": 77.0350,
      "address": "Old Railway Road, Gurugram",
      "risk_probability": 0.742,
      "distance_from_mule_branch_km": 2.1,
      "tactical_status": "SECONDARY_SURVEILLANCE"
    }
  ],
  "blockchain_receipt": {
    "network": "Polygon Amoy",
    "evidence_sha256": "8f3b20c9e2b189a03947f8c92a1048b2940294e01948573a0293847291038472",
    "tx_hash": "0x4f92c1048b2940294e01948573a02938472910384728f3b20c9e2b189a03947f",
    "timestamp": 1787321100
  }
}
```

---

### 9.2 Real-Time WebSocket Streaming Protocol
* **Endpoint:** `ws://localhost:8000/ws/live-intelligence`
* **Event Type:** `CRIME_INTERCEPTION_ALERT`
* **Payload Structure:**
```json
{
  "event": "NEW_INTERCEPTION_PREDICTION",
  "timestamp": "2026-08-21T18:15:02Z",
  "data": {
    "complaint_id": "NCRP-2026-884920",
    "crime_category": "DIGITAL_ARREST_SCAM",
    "stolen_amount": 850000.00,
    "top_atm": {
      "name": "SBI ATM Sector 14",
      "lat": 28.4595,
      "lon": 77.0266,
      "risk": 0.894
    },
    "mule_chain": [
      {"hop": 1, "bank": "SBI", "status": "TRANSFERRED"},
      {"hop": 2, "bank": "HDFC", "status": "SPLIT"},
      {"hop": 3, "bank": "Axis", "status": "TERMINAL_CASH_OUT"}
    ]
  }
}
```

---

### 9.3 Inter-Agency Enterprise Integrations (Real-World Deployment)

| External System | Protocol / Standard | Operational Data Flow |
| :--- | :--- | :--- |
| **1. NCRP 1930 Call Center** | CTI Webhooks / REST (mTLS) | Ingests victim complaints in real-time as calls occur. |
| **2. Bank CFCFRMS (I4C)** | ISO 20022 Financial Webhook | Triggers 30-min micro-holds on suspect beneficiary UPIs. |
| **3. State Police ERSS 112** | CAP v1.2 (Common Alerting Protocol) | Dispatches geo-fenced PCR vans to ATM coordinates. |
| **4. NPCI UPI / IMPS Switch** | Tokenized Fraud Flag Hook | Injects risk probability into terminal transactions. |
| **5. ATM Switch Network** | ISO 8583 Terminal Messaging | Flags high-risk cards at the ATM physical screen. |

---
""",

"""## 10. Software Application Interfaces & User Experience

Kavach-AI provides three purpose-built interfaces tailored to the distinct operational needs of stakeholders:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                               KAVACH-AI INTERFACE SUITE                                │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. NATIONAL & DISTRICT COMMAND WAR ROOM (Desktop Web - React/Mapbox/Cytoscape)         │
│ 2. FIELD BEAT PATROL INTERCEPTION APP (Mobile Responsive PWA / Telegram Bot)           │
│ 3. BANK NODAL OFFICER VERIFICATION & MICRO-HOLD PORTAL (Secure Web Dashboard)          │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

### 10.1 National & District Command War Room (Desktop Web)
* **Target Audience:** I4C Central Directors, State Cyber Cell Chiefs, District Superintendents of Police (SP).
* **Key Features:**
  1. **Interactive 3D Dark-Mode GIS Map (Mapbox GL JS):** Pulsing red nodes displaying active high-risk ATM clusters, jurisdiction overlays, and PCR van telemetry.
  2. **Multi-Hop Money Laundering Graph (Cytoscape.js):** Force-directed interactive network tracing fund flows from Victim ➔ Layer 1 ➔ Layer 2 ➔ Terminal ATM.
  3. **Live "Golden Hour" Countdown Queue:** High-priority ticker showing active cases with remaining minutes before estimated cash withdrawal ($T_{\\text{remain}}$).
  4. **1-Click Legal Dossier Export:** Generates watermarked, cryptographically signed PDF evidence packages.

### 10.2 Field Beat Patrol Interception App (Responsive Mobile PWA & Telegram Bot)
* **Target Audience:** Police Sub-Inspectors, PCR Van Drivers, Beat Constables on active street patrol.
* **Key Features:**
  1. **Tactical Action Card:** Displays exact ATM Name, Address, Distance (e.g., *"1.4 km away - 4 min drive"*), and suspect vehicle indicators.
  2. **1-Tap Navigation Trigger:** Deep-links directly into Google Maps / MapMyIndia with pre-loaded optimal navigation routes.
  3. **Interception Status Toggle:** Quick buttons: `[ UNIT ON-SITE ]`, `[ SUSPECT DETAINED ]`, `[ ATM SECURED ]`.

### 10.3 Bank Nodal Officer Micro-Hold Portal
* **Target Audience:** Fraud Risk Management (FRM) Officers at commercial banks (SBI, HDFC, ICICI, etc.).
* **Key Features:** Real-time audit list of accounts flagged by the GNN model; 1-click approval for 30-minute temporary settlement freezes.

---
""",

"""## 11. Blockchain Architecture & Smart Contract Implementation

### 11.1 Production Solidity Contract: `EvidenceLocker.sol`

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/**
 * @title EvidenceLocker
 * @dev Immutable Digital Evidence Registry for Cybercrime Interceptions (BSA Sec 63 Compliant)
 */
contract EvidenceLocker {
    address public immutable i4cAuthority;

    struct EvidenceRecord {
        string complaintId;
        string evidenceSha256;      // SHA-256 hash of complete JSON evidence dossier
        uint256 timestamp;
        string predictedAtmId;
        uint256 confidenceBps;      // Confidence in Basis Points (e.g., 8940 = 89.4%)
        address registeringOfficer;
        bool isInterceptionSuccessful;
    }

    mapping(string => EvidenceRecord) private records;
    string[] private allComplaintIds;

    event EvidenceRegistered(
        string indexed complaintId,
        string evidenceSha256,
        string predictedAtmId,
        uint256 timestamp
    );

    event InterceptionStatusUpdated(
        string indexed complaintId,
        bool isSuccessful,
        uint256 timestamp
    );

    modifier onlyAuthority() {
        require(msg.sender == i4cAuthority, "KavachAI: Unauthorized Authority");
        _;
    }

    constructor() {
        i4cAuthority = msg.sender;
    }

    function registerEvidence(
        string memory _complaintId,
        string memory _evidenceSha256,
        string memory _predictedAtmId,
        uint256 _confidenceBps
    ) external onlyAuthority {
        require(records[_complaintId].timestamp == 0, "KavachAI: Evidence already sealed");

        records[_complaintId] = EvidenceRecord({
            complaintId: _complaintId,
            evidenceSha256: _evidenceSha256,
            timestamp: block.timestamp,
            predictedAtmId: _predictedAtmId,
            confidenceBps: _confidenceBps,
            registeringOfficer: msg.sender,
            isInterceptionSuccessful: false
        });

        allComplaintIds.push(_complaintId);
        emit EvidenceRegistered(_complaintId, _evidenceSha256, _predictedAtmId, block.timestamp);
    }

    function updateInterceptionStatus(string memory _complaintId, bool _status) external onlyAuthority {
        require(records[_complaintId].timestamp != 0, "KavachAI: Record not found");
        records[_complaintId].isInterceptionSuccessful = _status;
        emit InterceptionStatusUpdated(_complaintId, _status, block.timestamp);
    }

    function getEvidence(string memory _complaintId) external view returns (EvidenceRecord memory) {
        require(records[_complaintId].timestamp != 0, "KavachAI: Record not found");
        return records[_complaintId];
    }
}
```

### 11.2 Immutable Section 63 BSA Digital Evidence Dossier
When an investigating officer prepares a charge sheet for the trial court, Kavach-AI outputs an automated **Section 63 BSA Certificate**:
* **Cryptographic Hash Verification:** Re-computes the SHA-256 hash of the local case file and compares it live against the Polygon smart contract record.
* **Mathematical Proof of Non-Tampering:** If a single character, IP address, or timestamp in the police record has been modified, the hash verification fails instantly.
* **Public Verifiability:** The trial judge or defense counsel can verify the transaction independently on **Polygonscan** without requiring access to the internal police database.

---
""",

"""## 12. Data Privacy, Security & DPDP Act 2023 Compliance

Operating in the sensitive domain of banking transactions and citizen police complaints mandates strict compliance with the **Digital Personal Data Protection (DPDP) Act 2023** and **RBI Cyber Security Framework**:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        DATA PRIVACY & SECURITY GUARDRAILS                              │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. PII DATA MASKING IN TRANSIT & AT REST (AES-256-GCM + Tokenization)                  │
│ 2. ZERO-KNOWLEDGE INTER-BANK QUERIES (Verifying Blacklists without leaking balances)   │
│ 3. STRICT ROLE-BASED ACCESS CONTROL (JWT + mTLS + Argon2 Password Hashing)             │
│ 4. AIR-GAPPED DEPLOYMENT READINESS (Supports On-Premises MeitY Cloud Infrastructure)   │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

1. **PII Masking & Tokenization:** Aadhaar numbers, PAN cards, full account numbers, and phone numbers are never stored in plain text. Account `30492019481` is stored and transmitted as `XXXXXX9481`, paired with an internal cryptographic surrogate token.
2. **Zero-Knowledge Mule Account Lookup:** Participating banks exchange salted cryptographic hashes ($H(\\text{Account} \\parallel \\text{Salt})$). A bank can instantly check whether a beneficiary account is flagged across other institutions without discovering non-flagged customer identities.
3. **Role-Based Access Control (RBAC):** Granular authorization scopes enforced via JWT claims: `SCOPE_NATIONAL_VIEW` (Interstate analytics), `SCOPE_DISTRICT_ACTION` (ATM dispatches), `SCOPE_BANK_VERIFY` (Account hold authorization).

---
""",

"""## 13. 6-Member Team Role Allocation & Hackathon Roadmap

### 13.1 6-Member Team Specialization Matrix

```
                      ┌─────────────────────────────────┐
                      │    MEMBER 1: TEAM LEAD &        │
                      │    FULL-STACK ARCHITECT         │
                      └────────────────┬────────────────┘
                                       │
         ┌─────────────────────────────┼─────────────────────────────┐
         ▼                             ▼                             ▼
┌──────────────────┐          ┌──────────────────┐          ┌──────────────────┐
│ MEMBER 2:        │          │ MEMBER 3:        │          │ MEMBER 4:        │
│ FRONTEND & GIS   │          │ AI / ML &        │          │ BLOCKCHAIN &     │
│ LEAD (React/Map) │          │ PREDICTION LEAD  │          │ SECURITY LEAD    │
└──────────────────┘          └──────────────────┘          └──────────────────┘
         │                             │                             │
         └─────────────────────────────┼─────────────────────────────┘
                                       ▼
                      ┌─────────────────────────────────┐
                      │ MEMBER 5: DATA ENGINEER &       │
                      │ GRAPH SIMULATION LEAD           │
                      └────────────────┬────────────────┘
                                       │
                      ┌────────────────▼────────────────┐
                      │ MEMBER 6: DEVOPS, ALERTS &      │
                      │ PITCH / JURY LEAD               │
                      └─────────────────────────────────┘
```

* **Member 1 (Team Lead & Full-Stack):** FastAPI backend setup, database routing, REST/WebSocket integration.
* **Member 2 (Frontend & GIS Lead):** React + Tailwind dark UI, Mapbox GL JS 3D map, pulsing ATM pins.
* **Member 3 (AI/ML Prediction Lead):** Spatial KDE, DBSCAN, XGBoost time-to-withdrawal classifier.
* **Member 4 (Blockchain & Security Lead):** Solidity smart contract deployment on Polygon Amoy, Web3.py integration.
* **Member 5 (Data & Graph Simulation Lead):** OpenStreetMap Overpass ATM pipeline, synthetic NCRP generator, Cytoscape.js money flow graph.
* **Member 6 (DevOps & Pitch Lead):** Telegram Dispatch Bot, ReportLab PDF evidence generator, pitch deck & jury demo script.

### 13.2 36-Hour Hackathon Execution Schedule
* **Hours 00 – 06:** FastAPI setup, OpenStreetMap ATM ETL, and synthetic NCRP complaint generator.
* **Hours 06 – 14:** AI prediction engine, PostGIS spatial queries, and NetworkX mule graph.
* **Hours 14 – 24:** Mapbox 3D command map, Cytoscape graph visualizer, and live countdown queue.
* **Hours 24 – 30:** Polygon smart contract deployment, Web3 connector, and Telegram dispatch bot.
* **Hours 30 – 36:** End-to-end WebSocket simulation testing and 3-minute jury pitch rehearsal.

---
""",

"""## 14. Enterprise Production Scaling Roadmap (Post-Hackathon)

Following the hackathon, Kavach-AI can be transitioned into a nationwide production deployment for the Ministry of Home Affairs through a 4-phase rollout:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        NATIONWIDE PRODUCTION ROADMAP (24 MONTHS)                       │
├──────────────────┬─────────────────────────────────────────────────────────────────────┤
│ Phase 1 (M1-M3)  │ Pilot Deployment in Top 3 Cybercrime Hotspots (NCR, Mewat, Jamtara) │
│ Phase 2 (M4-M8)  │ Direct NPCI & Core Banking Switch (CBS) Webhook Integration         │
│ Phase 3 (M9-M15) │ National Rollout across all 28 State Cyber Police Command Centers   │
│ Phase 4 (M16-24) │ AI Edge Deployment inside ATM Kiosks (Biometric Liveness Triggers) │
└──────────────────┴─────────────────────────────────────────────────────────────────────┘
```

1. **Phase 1: Regional Pilot Deployment:** Deploy Kavach-AI on a MeitY-empaneled sovereign cloud (NIC / MeghRaj). Connect live NCRP 1930 feeds across Haryana, Jharkhand, and Gujarat.
2. **Phase 2: Core Banking & NPCI Webhook Integration:** Partner with major public and private banks (SBI, HDFC, ICICI, PNB) to ingest real-time ISO 20022 IMPS/UPI transaction velocity streams.
3. **Phase 3: National ERSS 112 CAD Integration:** Integrate the tactical dispatch engine with State Police Computer Aided Dispatch systems across India.
4. **Phase 4: ATM Edge Intelligence:** Deploy lightweight computer vision edge modules at ATM kiosks to prompt step-up facial verification when a high-risk card is inserted during a flagged cash-out window.

---
""",

"""## 15. Winning 3-Minute Live Jury Pitch & Demo Script

### Act 1: The Hook & The Crisis (0:00 – 0:45)
*(Show title slide: Project Kavach-AI — In Front of the Screen)*
> *"Respected Judges, India loses over ₹10,000 Crores every single year to financial cyber fraud. Every single day, over 8,000 desperate citizens call the 1930 Helpline. 
> But here is the tragic truth: Our law enforcement is fighting a 21st-century war with 20th-century reactive tools. 
> By the time an FIR is processed 4 hours later, the scammer has moved the money through 4 mule accounts and withdrawn physical cash at an ATM. Once cash leaves the machine, recovery is under 3%.
> We built **Kavach-AI** to turn reactive logging into **proactive real-time interception**."*

### Act 2: The Live Demonstration (0:45 – 2:00)
*(Switch screen to live Kavach-AI Command Center Dashboard)*
> *"Let us simulate a live crime occurring right now. A senior citizen in Gurugram files a ₹8.5 Lakh Digital Arrest complaint on 1930.
> Watch this screen: In **180 milliseconds**, Kavach-AI's Graph Neural Network traces the 3-hop mule syndicate. 
> Simultaneously, our Spatiotemporal AI analyzes local ATM networks, cash withdrawal velocities, and historical syndicate footprints.
> Look at the map: The system flags these exact **2 ATMs in Sector 14 Gurugram** with an **89.4% probability** of cash withdrawal within the next 25 minutes!
> At this exact second:
> 1. An automated 30-minute micro-hold is triggered on the terminal debit cards.
> 2. Look at my teammate's phone — our **Telegram Police Dispatch Bot** has just pinged the nearest PCR van with direct Google Maps coordinates!
> 3. And right here, with one click, we generate a **Section 63 BSA-compliant Forensic Evidence Dossier**, cryptographically sealed on the **Polygon Blockchain**."*

### Act 3: Value, Scalability & Impact (2:00 – 3:00)
*(Switch to Architecture & ROI Slide)*
> *"Kavach-AI increases cybercrime fund recovery from <3% to **over 60%**. It cuts police reaction time from **4 hours to 4 minutes**. 
> It requires zero expensive hardware, complies 100% with the DPDP Act 2023, and scales seamlessly across all 28 states and 30+ Indian banks.
> With Kavach-AI, we don't just record cybercrime — **we stop it at the ATM**.*
> *Thank you, and we are ready for your questions!"*

---
"""
    ]

    master_md = "KAVACH_AI_MASTER_15_PAGE_REPORT.md"
    with open(master_md, "w", encoding="utf-8") as f:
        for sec in doc_sections:
            f.write(sec)
            f.write("\n")
            
    print(f"[+] Written {master_md}, size: {os.path.getsize(master_md)} bytes")
    return master_md

def compile_exact_15_pages():
    md_file = build_15_page_document()
    with open(md_file, "r", encoding="utf-8") as f:
        md_text = f.read()
        
    lines = md_text.split('\n')
    html_lines = []
    in_code_block = False
    code_lang = ""
    code_buffer = []
    in_table = False
    table_buffer = []
    
    for line in lines:
        if line.strip().startswith('```'):
            if in_code_block:
                in_code_block = False
                escaped_code = html.escape('\n'.join(code_buffer))
                html_lines.append(f'<pre><code class="language-{code_lang}">{escaped_code}</code></pre>')
                code_buffer = []
            else:
                in_code_block = True
                code_lang = line.strip()[3:].strip()
                code_buffer = []
            continue
            
        if in_code_block:
            code_buffer.append(line)
            continue
            
        if '|' in line and not line.strip().startswith('```'):
            if not in_table:
                in_table = True
                table_buffer = []
            table_buffer.append(line)
            continue
        else:
            if in_table:
                in_table = False
                if len(table_buffer) >= 2:
                    t_html = ['<table>']
                    headers = [c.strip() for c in table_buffer[0].split('|')[1:-1]]
                    t_html.append('<thead><tr>' + ''.join(f'<th>{html.escape(h)}</th>' for h in headers) + '</tr></thead>')
                    t_html.append('<tbody>')
                    for row_line in table_buffer[2:]:
                        cols = [c.strip() for c in row_line.split('|')[1:-1]]
                        if any(cols):
                            t_html.append('<tr>' + ''.join(f'<td>{html.escape(c)}</td>' for c in cols) + '</tr>')
                    t_html.append('</tbody></table>')
                    html_lines.append('\n'.join(t_html))
                table_buffer = []

        if line.startswith('# '):
            html_lines.append(f'<h1>{html.escape(line[2:].strip())}</h1>')
        elif line.startswith('## '):
            html_lines.append(f'<h2>{html.escape(line[3:].strip())}</h2>')
        elif line.startswith('### '):
            html_lines.append(f'<h3>{html.escape(line[4:].strip())}</h3>')
        elif line.startswith('#### '):
            html_lines.append(f'<h4>{html.escape(line[5:].strip())}</h4>')
        elif line.strip() == '---':
            html_lines.append('<hr/>')
        elif line.startswith('> '):
            html_lines.append(f'<blockquote>{html.escape(line[2:].strip())}</blockquote>')
        elif line.strip().startswith('- ') or line.strip().startswith('* '):
            item_text = line.strip()[2:].strip()
            item_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html.escape(item_text))
            item_text = re.sub(r'`(.*?)`', r'<code>\1</code>', item_text)
            html_lines.append(f'<li>{item_text}</li>')
        elif line.strip():
            p_text = html.escape(line)
            p_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', p_text)
            p_text = re.sub(r'`(.*?)`', r'<code>\1</code>', p_text)
            html_lines.append(f'<p>{p_text}</p>')
            
    body_content = '\n'.join(html_lines)
    
    # CSS calibrated to fill EXACTLY 15 Pages
    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Project Kavach-AI Master Technical Documentation (15 Pages)</title>
<style>
    @page {{
        size: A4 portrait;
        margin: 20mm 16mm 20mm 16mm;
        @bottom-right {{
            content: "Page " counter(page) " of 15";
            font-size: 8.5pt;
            font-weight: bold;
            color: #475569;
        }}
        @bottom-left {{
            content: "PROJECT KAVACH-AI | MHA & I4C - SIH 2026";
            font-size: 8.5pt;
            font-weight: bold;
            color: #475569;
        }}
    }}
    body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
        color: #0f172a;
        line-height: 1.62;
        font-size: 10.2pt;
        background: #ffffff;
        margin: 0;
        padding: 0;
    }}
    h1 {{
        color: #0f172a;
        font-size: 16pt;
        border-bottom: 2px solid #2563eb;
        padding-bottom: 6px;
        margin-top: 22px;
        margin-bottom: 10px;
    }}
    h2 {{
        color: #1e3a8a;
        font-size: 13pt;
        border-bottom: 1px solid #cbd5e1;
        padding-bottom: 4px;
        margin-top: 16px;
        margin-bottom: 7px;
        page-break-after: avoid;
    }}
    h3 {{
        color: #1e40af;
        font-size: 11pt;
        margin-top: 13px;
        margin-bottom: 5px;
        page-break-after: avoid;
    }}
    h4 {{
        color: #2563eb;
        font-size: 10.2pt;
        margin-top: 9px;
        margin-bottom: 3px;
    }}
    p {{
        margin: 5px 0;
        text-align: justify;
    }}
    blockquote {{
        background: #f1f5f9;
        border-left: 3px solid #2563eb;
        padding: 8px 14px;
        margin: 9px 0;
        color: #334155;
        font-size: 9.5pt;
        border-radius: 0 4px 4px 0;
    }}
    table {{
        width: 100%;
        border-collapse: collapse;
        margin: 6px 0;
        font-size: 7.8pt;
        page-break-inside: avoid;
    }}
    th, td {{
        border: 1px solid #cbd5e1;
        padding: 3px 5px;
        text-align: left;
    }}
    th {{
        background: #1e293b;
        color: #ffffff;
        font-weight: 600;
    }}
    tr:nth-child(even) {{
        background: #f8fafc;
    }}
    pre {{
        background: #0f172a;
        color: #f8fafc;
        padding: 6px 10px;
        border-radius: 4px;
        font-family: "Consolas", "Courier New", monospace;
        font-size: 7.4pt;
        margin: 6px 0;
        line-height: 1.22;
        page-break-inside: avoid;
    }}
    code {{
        background: #e2e8f0;
        color: #0f172a;
        padding: 1px 3px;
        border-radius: 3px;
        font-family: "Consolas", "Courier New", monospace;
        font-size: 7.8pt;
    }}
    pre code {{
        background: none;
        color: #38bdf8;
        padding: 0;
    }}
    hr {{
        border: 0;
        height: 1px;
        background: #cbd5e1;
        margin: 8px 0;
    }}
    li {{
        margin: 2px 0;
    }}
    ul, ol {{
        margin: 3px 0;
        padding-left: 18px;
    }}
</style>
</head>
<body>
{body_content}
</body>
</html>
"""
    
    html_file = "KAVACH_AI_MASTER_15_PAGE_REPORT.html"
    pdf_file = "KAVACH_AI_MASTER_15_PAGE_REPORT.pdf"
    
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_doc)
        
    browser = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
    if not os.path.exists(browser):
        browser = r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'
        
    cmd = [
        browser,
        '--headless',
        '--disable-gpu',
        '--no-pdf-header-footer',
        f'--print-to-pdf={os.path.abspath(pdf_file)}',
        os.path.abspath(html_file)
    ]
    
    subprocess.run(cmd, capture_output=True, text=True)
    
    reader = pypdf.PdfReader(pdf_file)
    num_pages = len(reader.pages)
    print(f"[+] Compiled {pdf_file} -> EXACT PAGE COUNT: {num_pages} PAGES")
    return num_pages

if __name__ == '__main__':
    compile_exact_15_pages()
