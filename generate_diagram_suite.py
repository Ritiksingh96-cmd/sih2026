import os

def create_diagrams_html():
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>PROJECT DURGAM - Master Visual Diagram Suite (SIH 2026)</title>
<script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>
    :root {
        --bg-dark: #070b14;
        --card-bg: #0f172a;
        --border-color: #334155;
        --accent-blue: #38bdf8;
        --accent-red: #ef4444;
        --accent-green: #10b981;
        --text-main: #f8fafc;
        --text-muted: #94a3b8;
    }
    * {
        box-sizing: border-box;
        margin: 0;
        padding: 0;
    }
    body {
        font-family: 'Inter', -apple-system, sans-serif;
        background-color: var(--bg-dark);
        color: var(--text-main);
        line-height: 1.6;
        padding: 40px 20px;
    }
    .container {
        max-width: 1280px;
        margin: 0 auto;
    }
    header {
        text-align: center;
        margin-bottom: 50px;
        border-bottom: 1px solid var(--border-color);
        padding-bottom: 30px;
    }
    .badge {
        display: inline-block;
        padding: 6px 14px;
        background: rgba(56, 189, 248, 0.15);
        color: var(--accent-blue);
        border: 1px solid rgba(56, 189, 248, 0.3);
        border-radius: 9999px;
        font-size: 13px;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 16px;
    }
    h1 {
        font-size: 36px;
        font-weight: 800;
        letter-spacing: -0.5px;
        background: linear-gradient(135deg, #ffffff 0%, #94a3b8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 12px;
    }
    .subtitle {
        color: var(--text-muted);
        font-size: 16px;
        max-width: 750px;
        margin: 0 auto;
    }
    .nav-tabs {
        display: flex;
        justify-content: center;
        gap: 12px;
        margin-bottom: 40px;
        flex-wrap: wrap;
    }
    .nav-btn {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        color: var(--text-muted);
        padding: 10px 18px;
        border-radius: 8px;
        cursor: pointer;
        font-weight: 600;
        font-size: 14px;
        transition: all 0.2s;
    }
    .nav-btn:hover, .nav-btn.active {
        background: rgba(56, 189, 248, 0.15);
        color: var(--accent-blue);
        border-color: var(--accent-blue);
    }
    .diagram-card {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 16px;
        padding: 32px;
        margin-bottom: 48px;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.5);
    }
    .card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 24px;
        border-bottom: 1px solid rgba(51, 65, 85, 0.5);
        padding-bottom: 16px;
    }
    .card-title {
        font-size: 20px;
        font-weight: 700;
        color: var(--text-main);
        display: flex;
        align-items: center;
        gap: 10px;
    }
    .card-tag {
        font-size: 12px;
        font-family: 'JetBrains Mono', monospace;
        background: #1e293b;
        color: #38bdf8;
        padding: 4px 10px;
        border-radius: 6px;
    }
    .card-desc {
        color: var(--text-muted);
        font-size: 14px;
        margin-bottom: 24px;
        line-height: 1.6;
    }
    .mermaid-wrapper {
        background: #090e1a;
        border: 1px solid rgba(51, 65, 85, 0.4);
        border-radius: 12px;
        padding: 24px;
        overflow-x: auto;
        display: flex;
        justify-content: center;
    }
    .code-toggle {
        margin-top: 16px;
        background: transparent;
        border: none;
        color: var(--accent-blue);
        font-size: 13px;
        cursor: pointer;
        font-weight: 600;
    }
    pre.raw-code {
        display: none;
        background: #020617;
        padding: 16px;
        border-radius: 8px;
        margin-top: 12px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 12px;
        color: #cbd5e1;
        overflow-x: auto;
    }
</style>
</head>
<body>
<div class="container">
    <header>
        <span class="badge">MINISTRY OF HOME AFFAIRS (MHA) &bull; I4C &bull; SIH 2026 PS ID: 26184</span>
        <h1>PROJECT DURGAM — MASTER ARCHITECTURE DIAGRAMS</h1>
        <p class="subtitle">Comprehensive UML, Sequence, Data Flow, Prediction AI, Blockchain Governance & Network Deployment Diagrams for Hackathon Jury Evaluation.</p>
    </header>

    <!-- DIAGRAM 1: SEQUENCE -->
    <div class="diagram-card" id="seq">
        <div class="card-header">
            <div class="card-title"><span>⚡</span> 1. Real-Time Interception Sequence Diagram</div>
            <div class="card-tag">Chronological Message Flow (&lt; 180ms)</div>
        </div>
        <p class="card-desc">Shows the precise chronological execution from a citizen filing a complaint on 1930 Helpline to automated GNN graph traversal, Spatiotemporal KDE hotspot prediction, Polygon blockchain evidence sealing, sub-second NPCI micro-hold triggers, and police PCR van tactical dispatch.</p>
        <div class="mermaid-wrapper">
            <div class="mermaid">
sequenceDiagram
    autonumber
    actor Victim as 👤 Citizen / Victim
    participant 1930 as 📞 NCRP 1930 Gateway
    participant Ingest as ⚡ FastAPI Ingestion Svc
    participant Graph as 🕸️ GNN Mule Graph Engine
    participant AI as 🧠 Spatiotemporal KDE AI
    participant DB as 🗄️ PostgreSQL + PostGIS
    participant Web3 as ⛓️ Polygon Smart Contract
    participant Bank as 🏦 NPCI / Bank Micro-Hold
    participant Police as 🚔 Police PCR Van / CAD

    Victim->>1930: Dials 1930 / Reports ₹15L Digital Arrest
    1930->>Ingest: POST /api/v1/complaints/ingest (Webhook)
    activate Ingest
    Ingest->>DB: Store sanitized complaint & PII mask
    Ingest->>Graph: Trigger Multi-Hop Graph Traversal
    activate Graph
    Graph->>DB: Query 3-7 Hop Layering Transactions
    Graph-->>AI: Yield Layered Mule Nodes & Velocity Vector (V_mule)
    deactivate Graph
    
    activate AI
    AI->>DB: Query Candidate ATMs within Spatial Bandwidth (h_s)
    AI->>AI: Compute Spatiotemporal Probability P(ATM_k | Δt)
    AI-->>Ingest: Output Top 3 Predicted ATMs (Risk > 88%)
    deactivate AI

    par Parallel Sovereign Execution (< 500 ms)
        Ingest->>Web3: registerEvidence(SHA256, TopATM, Confidence)
        Ingest->>Bank: POST /api/v1/bank/micro-hold (Trigger 30-Min Freeze)
        Ingest->>Police: Push Geo-Fenced Alert (Telegram / ERSS 112)
    end
    deactivate Ingest

    Police->>Police: 1-Tap Google Maps Navigation to Target ATM
    Police->>Ingest: POST /api/v1/interceptions/update (Status: SECURED)
    Ingest->>Web3: updateInterceptionStatus(ComplaintID, SUCCESS)
    Web3-->>Police: BSA Sec 63 Immutable Evidence Block Confirmed
            </div>
        </div>
    </div>

    <!-- DIAGRAM 2: COMPONENT ARCHITECTURE -->
    <div class="diagram-card" id="arch">
        <div class="card-header">
            <div class="card-title"><span>🏗️</span> 2. Macro System Component Architecture</div>
            <div class="card-tag">Microservices & Infrastructure Layer</div>
        </div>
        <p class="card-desc">Illustrates the modular microservice architecture of Project DURGAM: Ingestion Gateway, In-Memory Graph Layer, Spatiotemporal AI, PostgreSQL/PostGIS, Polygon Blockchain Ledger, and the Tri-Interface Client Suite (War Room, Beat Patrol App, Bank Portal).</p>
        <div class="mermaid-wrapper">
            <div class="mermaid">
graph TB
    subgraph Client_Layer["🖥️ Presentation & Field Clients"]
        UI1["🖥️ National Command War Room<br/>(React 18 + Mapbox GL + Cytoscape)"]
        UI2["📱 Beat Patrol Field App<br/>(Responsive PWA + Telegram Bot)"]
        UI3["🏦 Bank Nodal Micro-Hold Portal<br/>(Tailwind Dark + ZK Lookup)"]
    end

    subgraph Gateway_Layer["⚡ API Gateway & Ingestion"]
        API["🚀 FastAPI REST & WebSocket Engine<br/>(Pydantic v2 • mTLS • RBAC)"]
        Queue["📬 Redis Pub/Sub & Celery Task Queue<br/>(Async Event Broker)"]
    end

    subgraph Intelligence_Core["🧠 AI & Graph Intelligence Engine"]
        GNN["🕸️ GNN Multi-Hop Mule Analyzer<br/>(PyTorch Geometric + NetworkX)"]
        KDE["📍 Spatiotemporal Hotspot Predictor<br/>(ST-KDE + XGBoost + Uber H3)"]
    end

    subgraph Storage_Layer["🗄️ Sovereign Storage Tier (NIC / MeghRaj)"]
        PG[("🐘 PostgreSQL 16 + PostGIS<br/>(Spatial Geometries & ATM Clusters)")]
        Cache[("⚡ Redis In-Memory Cache<br/>(Active Velocity Windows)")]
    end

    subgraph Trust_Layer["⛓️ Sovereign Blockchain Ledger"]
        SC["📜 EvidenceLocker.sol<br/>(Polygon Amoy / EVM Layer-2)"]
        Web3Py["🔌 Web3.py Notary Connector<br/>(SHA-256 State Seal)"]
    end

    subgraph External_Interfacing["🌐 National Government & Banking Switches"]
        NCRP["📞 NCRP 1930 Helpline CTI"]
        NPCI["🏦 NPCI / CFCFRMS Banking Webhooks"]
        ERSS["🚔 State Police ERSS 112 CAD"]
    end

    %% Connections
    NCRP -->|Complaint Webhook| API
    API <--> Queue
    Queue --> GNN
    Queue --> KDE
    GNN <--> PG
    KDE <--> PG
    GNN --> KDE
    KDE -->|Hotspot Probabilities| API
    API -->|Live WS Broadcast| UI1
    API -->|Geo-Fenced Push| UI2
    API -->|Freeze Notice| UI3
    API -->|Trigger Hold| NPCI
    API -->|CAD Dispatch| ERSS
    API --> Web3Py
    Web3Py <--> SC
            </div>
        </div>
    </div>

    <!-- DIAGRAM 3: DATA FLOW DIAGRAM (DFD LEVEL 1) -->
    <div class="diagram-card" id="dfd">
        <div class="card-header">
            <div class="card-title"><span>📊</span> 3. Data Flow Diagram (DFD Level 1)</div>
            <div class="card-tag">Information Pipelines & Boundary Protection</div>
        </div>
        <p class="card-desc">Visualizes how raw grievance data enters the system, undergoes PII tokenization, traverses graph analyzers, and fans out to law enforcement and banking networks with zero third-party leakage.</p>
        <div class="mermaid-wrapper">
            <div class="mermaid">
flowchart LR
    V[👤 Citizen] -->|1. Raw Complaint & Amount| P1[1.0 Ingestion & PII Masking]
    P1 -->|2. Tokenized Complaint| D1[(D1: Complaints DB)]
    P1 -->|3. Initial Beneficiary IFSC/Account| P2[2.0 Graph Network Extractor]
    
    D2[(D2: Transaction Stream)] -->|4. Layering Hops| P2
    P2 -->|5. Terminal Mule Accounts & Velocity| P3[3.0 Spatiotemporal Hotspot Engine]
    
    D3[(D3: Indian ATM Geo DB)] -->|6. ATM Coordinates & Clustered Logs| P3
    P3 -->|7. Ranked ATM Coordinates & Probabilities| P4[4.0 Automated Intervention Dispatcher]
    
    P4 -->|8. Push Emergency Notification| P5[🚔 Beat Patrol PCR Unit]
    P4 -->|9. Trigger 30-Min Micro-Hold| B1[🏦 NPCI / Beneficiary Bank]
    P4 -->|10. SHA-256 Hashed Evidence Record| BC[(⛓️ Polygon Evidence Ledger)]
    
    P5 -->|11. Interception Status & Recovery Report| P4
    P4 -->|12. Final Case Sealed Dossier| CRT[⚖️ Trial Court Judiciary]
            </div>
        </div>
    </div>

    <!-- DIAGRAM 4: CLASS DIAGRAM -->
    <div class="diagram-card" id="class">
        <div class="card-header">
            <div class="card-title"><span>📦</span> 4. Object-Oriented Domain Class Diagram</div>
            <div class="card-tag">Entity Relationships & Data Models</div>
        </div>
        <p class="card-desc">Defines the underlying Python / Pydantic v2 and PostgreSQL entity models representing Complaints, Transactions, Mule Nodes, ATMs, Predictions, and Blockchain Notary Receipts.</p>
        <div class="mermaid-wrapper">
            <div class="mermaid">
classDiagram
    class CitizenComplaint {
        +String complaintId
        +DateTime incidentTimestamp
        +String crimeCategory
        +Double debitedAmountINR
        +String victimState
        +String victimDistrict
        +String initialMuleAccountMask
        +String status
        +ingestComplaint()
        +sanitizePII()
    }

    class TransactionHop {
        +String transactionId
        +String fromAccountHash
        +String toAccountHash
        +Double amountINR
        +DateTime transferTimestamp
        +Int hopLevel
        +Double timeDeltaMinutes
        +computeHopVelocity()
    }

    class MuleAccount {
        +String accountHash
        +String bankIFSC
        +String branchCity
        +Boolean isBlacklisted
        +Double riskScore
        +verifyZkHash()
        +applyMicroHold()
    }

    class AtmNode {
        +String atmId
        +String bankName
        +Double latitude
        +Double longitude
        +String locationAddress
        +Int historicalCashoutCount
        +Boolean isOperational
        +calculateDistance(lat, lon)
    }

    class SpatiotemporalPrediction {
        +String predictionId
        +String complaintId
        +String topAtmId
        +Double confidenceScore
        +Int estimatedMinutesToCashout
        +List~AtmNode~ candidateAtms
        +generateIsochroneBuffer()
    }

    class BlockchainEvidenceRecord {
        +String complaintId
        +String evidenceSha256
        +BigInt blockTimestamp
        +String predictedAtmId
        +Int confidenceBps
        +Address registeringOfficer
        +Boolean isInterceptionSuccessful
        +sealOnChain()
        +verifyEvidenceIntegrity()
    }

    class PatrolUnit {
        +String unitId
        +String vehicleNumber
        +Double currentLat
        +Double currentLon
        +String officerPhone
        +String status
        +dispatchToTarget()
    }

    CitizenComplaint "1" --> "*" TransactionHop : creates
    TransactionHop "*" --> "1" MuleAccount : routes_to
    CitizenComplaint "1" --> "1" SpatiotemporalPrediction : triggers
    SpatiotemporalPrediction "*" --> "1" AtmNode : targets
    CitizenComplaint "1" --> "1" BlockchainEvidenceRecord : notarized_as
    SpatiotemporalPrediction "1" --> "1" PatrolUnit : dispatches
            </div>
        </div>
    </div>

    <!-- DIAGRAM 5: AIR-GAPPED DEPLOYMENT TOPOLOGY -->
    <div class="diagram-card" id="deploy">
        <div class="card-header">
            <div class="card-title"><span>🔒</span> 5. Air-Gapped Sovereign Deployment Topology</div>
            <div class="card-tag">MeitY-Empaneled Cloud & Intranet Security</div>
        </div>
        <p class="card-desc">Shows how Project DURGAM is hosted strictly on sovereign infrastructure (NIC / MeghRaj) with FIPS 140-3 Hardware Security Modules (HSM), mTLS encrypted gateways, and zero third-party cloud trackers.</p>
        <div class="mermaid-wrapper">
            <div class="mermaid">
graph TD
    subgraph Sovereign_NIC_MeghRaj["🇮🇳 Sovereign Cloud Border (NIC / MeghRaj / GovCloud)"]
        subgraph DMZ_Layer["🛡️ Secure DMZ & Ingress (mTLS 1.3)"]
            WAF["Sovereign WAF & Rate Limiter"]
            LB["Reverse Proxy & Load Balancer"]
        end

        subgraph App_Cluster["⚙️ App Cluster (Air-Gapped Intranet)"]
            API1["FastAPI Pod 1"]
            API2["FastAPI Pod 2"]
            GNN_WORKER["PyTorch GNN Worker Pod"]
            KDE_WORKER["Spatiotemporal KDE Worker Pod"]
        end

        subgraph Database_Cluster["🗄️ Sovereign Storage Tier (AES-256)"]
            PG_PRIMARY[("PostgreSQL 16 + PostGIS Primary")]
            PG_REPLICA[("PostgreSQL 16 Read Replica")]
            REDIS_CLUSTER[("Redis In-Memory Cluster")]
        end

        subgraph Security_Tier["🔐 Hardware Security Module (HSM)"]
            HSM["FIPS 140-3 Level 4 HSM<br/>(Master Blockchain & Data Encryption Keys)"]
        end
    end

    subgraph External_Entities["🌐 External Nodes"]
        NCRP_GW["1930 Helpline CTI Webhook"]
        BANK_GW["NPCI / Bank CBS Core Gateway"]
        POLICE_CAD["State Police ERSS 112 CAD"]
        POLYGON["Polygon Amoy Sovereign Node"]
    end

    NCRP_GW -->|Encrypted HTTPS (mTLS)| WAF
    BANK_GW <-->|ISO 20022 Financial Webhook| WAF
    POLICE_CAD <-->|CAP v1.2 Dispatch Bridge| WAF
    
    WAF --> LB
    LB --> API1
    LB --> API2
    
    API1 <--> GNN_WORKER
    API2 <--> KDE_WORKER
    
    API1 <--> PG_PRIMARY
    API2 <--> PG_PRIMARY
    PG_PRIMARY -->|Streaming Replication| PG_REPLICA
    
    API1 <--> REDIS_CLUSTER
    API2 <--> REDIS_CLUSTER
    
    API1 <--> HSM
    API2 <--> HSM
    API1 -->|Sign & Broadcast (RPC)| POLYGON
            </div>
        </div>
    </div>
</div>

<script>
    mermaid.initialize({
        startOnLoad: true,
        theme: 'dark',
        themeVariables: {
            darkMode: true,
            background: '#090e1a',
            primaryColor: '#0284c7',
            primaryTextColor: '#f8fafc',
            primaryBorderColor: '#38bdf8',
            lineColor: '#38bdf8',
            secondaryColor: '#1e293b',
            tertiaryColor: '#0f172a'
        }
    });
</script>
</body>
</html>
"""
    with open("DURGAM_SYSTEM_DIAGRAMS.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print("[+] Generated DURGAM_SYSTEM_DIAGRAMS.html")

if __name__ == '__main__':
    create_diagrams_html()
