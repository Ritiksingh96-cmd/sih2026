# 📊 Project DURGAM: Master Architecture & UML Diagrams
### *Official System Design Specifications for Smart India Hackathon 2026 (PS ID: 26184)*

This document contains the complete visual and technical diagram suite for **Project DURGAM** (**D**ynamic **U**nified **R**isk-**G**rid & **A**nalytics **M**odule).

---

## 1. ⚡ Real-Time Interception Sequence Diagram
*Chronological message flow from citizen 1930 report to automated GNN layering, Spatiotemporal KDE scoring, Polygon smart contract notarization, and on-site police interception (< 180ms).*

```mermaid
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
```

---

## 2. 🏗️ Macro System Component Architecture
*Illustrates the microservice decomposition across the Ingestion Gateway, In-Memory Graph Layer, Spatiotemporal AI, Sovereign PostGIS Storage, and Blockchain Trust Ledger.*

```mermaid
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
```

---

## 3. 📊 Data Flow Diagram (DFD Level 1)
*Maps the granular input-process-output transformation of complaint data with DPDP Act 2023 zero-knowledge tokenization.*

```mermaid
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
```

---

## 4. 📦 Object-Oriented Domain Class Diagram
*Defines entity structures, attributes, and relationships across the platform.*

```mermaid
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
```

---

## 5. 🔒 Air-Gapped Sovereign Deployment Topology
*Details the physical and network infrastructure deployed on MeitY-empaneled sovereign clouds (NIC / MeghRaj) with Hardware Security Modules (HSM).*

```mermaid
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
```
