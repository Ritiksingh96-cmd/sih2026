import json
import uuid

def generate_id():
    return "AAAAAA" + uuid.uuid4().hex[:18]

def build_staruml_mdj():
    project_id = "AAAAAAFF+h6SjaM2Hec="
    model_id = "AAAAAAFF+qBWK6M3Z8Y="
    
    # 1. CLASS DIAGRAM MODEL & VIEW
    class_diag_id = generate_id()
    
    # Classes
    classes_data = [
        {
            "name": "CitizenComplaint",
            "attrs": ["complaintId: String", "incidentTimestamp: DateTime", "crimeCategory: String", "debitedAmountINR: Double", "victimState: String", "victimDistrict: String", "initialMuleAccountMask: String", "status: String"],
            "ops": ["ingestComplaint()", "sanitizePII()"],
            "x": 40, "y": 40, "w": 220, "h": 220
        },
        {
            "name": "TransactionHop",
            "attrs": ["transactionId: String", "fromAccountHash: String", "toAccountHash: String", "amountINR: Double", "transferTimestamp: DateTime", "hopLevel: Int", "timeDeltaMinutes: Double"],
            "ops": ["computeHopVelocity()"],
            "x": 340, "y": 40, "w": 220, "h": 200
        },
        {
            "name": "MuleAccount",
            "attrs": ["accountHash: String", "bankIFSC: String", "branchCity: String", "isBlacklisted: Boolean", "riskScore: Double"],
            "ops": ["verifyZkHash()", "applyMicroHold()"],
            "x": 640, "y": 40, "w": 200, "h": 180
        },
        {
            "name": "AtmNode",
            "attrs": ["atmId: String", "bankName: String", "latitude: Double", "longitude: Double", "locationAddress: String", "historicalCashoutCount: Int", "isOperational: Boolean"],
            "ops": ["calculateDistance(lat, lon)"],
            "x": 640, "y": 320, "w": 220, "h": 200
        },
        {
            "name": "SpatiotemporalPrediction",
            "attrs": ["predictionId: String", "complaintId: String", "topAtmId: String", "confidenceScore: Double", "estimatedMinutesToCashout: Int"],
            "ops": ["generateIsochroneBuffer()", "evaluateRiskHotspots()"],
            "x": 340, "y": 320, "w": 240, "h": 180
        },
        {
            "name": "BlockchainEvidenceRecord",
            "attrs": ["complaintId: String", "evidenceSha256: String", "blockTimestamp: BigInt", "predictedAtmId: String", "confidenceBps: Int", "registeringOfficer: Address", "isInterceptionSuccessful: Boolean"],
            "ops": ["sealOnChain()", "verifyEvidenceIntegrity()"],
            "x": 40, "y": 320, "w": 240, "h": 210
        },
        {
            "name": "PatrolUnit",
            "attrs": ["unitId: String", "vehicleNumber: String", "currentLat: Double", "currentLon: Double", "officerPhone: String", "status: String"],
            "ops": ["dispatchToTarget()", "updateFieldStatus()"],
            "x": 340, "y": 560, "w": 220, "h": 180
        }
    ]
    
    uml_classes = []
    class_views = []
    
    for c in classes_data:
        c_id = generate_id()
        c["id"] = c_id
        
        attributes = []
        for a in c["attrs"]:
            a_parts = a.split(":")
            a_name = a_parts[0].strip()
            a_type = a_parts[1].strip() if len(a_parts) > 1 else "String"
            attributes.append({
                "_type": "UMLAttribute",
                "_id": generate_id(),
                "_parent": {"$ref": c_id},
                "name": a_name,
                "type": a_type
            })
            
        operations = []
        for op in c["ops"]:
            op_name = op.replace("()", "")
            operations.append({
                "_type": "UMLOperation",
                "_id": generate_id(),
                "_parent": {"$ref": c_id},
                "name": op_name
            })
            
        uml_class = {
            "_type": "UMLClass",
            "_id": c_id,
            "_parent": {"$ref": model_id},
            "name": c["name"],
            "attributes": attributes,
            "operations": operations
        }
        uml_classes.append(uml_class)
        
        # View
        class_view = {
            "_type": "UMLClassView",
            "_id": generate_id(),
            "_parent": {"$ref": class_diag_id},
            "model": {"$ref": c_id},
            "font": "Arial;13;0",
            "left": c["x"],
            "top": c["y"],
            "width": c["w"],
            "height": c["h"],
            "nameCompartment": {
                "_type": "UMLNameCompartmentView",
                "_id": generate_id(),
                "model": {"$ref": c_id},
                "font": "Arial;13;1",
                "left": c["x"],
                "top": c["y"],
                "width": c["w"],
                "height": 25,
                "text": c["name"]
            }
        }
        class_views.append(class_view)

    # Class Diagram Document
    class_diagram = {
        "_type": "UMLClassDiagram",
        "_id": class_diag_id,
        "_parent": {"$ref": model_id},
        "name": "DURGAM_Domain_Class_Diagram",
        "ownedViews": class_views
    }
    
    # 2. USE CASE DIAGRAM
    usecase_diag_id = generate_id()
    actors = [
        {"name": "Citizen_Victim", "x": 50, "y": 80},
        {"name": "1930_Call_Operator", "x": 50, "y": 240},
        {"name": "Cyber_Police_Commander", "x": 50, "y": 400},
        {"name": "Beat_Patrol_Officer", "x": 750, "y": 120},
        {"name": "Bank_Nodal_Officer", "x": 750, "y": 300},
        {"name": "Trial_Court_Judge", "x": 750, "y": 480}
    ]
    use_cases = [
        {"name": "Report Cyber Fraud Grievance", "x": 280, "y": 60, "w": 220, "h": 50},
        {"name": "Ingest & Mask PII Complaint", "x": 280, "y": 140, "w": 220, "h": 50},
        {"name": "Trace Multi-Hop Mule Ring", "x": 280, "y": 220, "w": 220, "h": 50},
        {"name": "Forecast ATM Hotspots (ST-KDE)", "x": 280, "y": 300, "w": 220, "h": 50},
        {"name": "Receive Tactical GPS Dispatch", "x": 280, "y": 380, "w": 220, "h": 50},
        {"name": "Trigger 30-Min Bank Micro-Hold", "x": 280, "y": 460, "w": 220, "h": 50},
        {"name": "Seal Evidence on Polygon (BSA 63)", "x": 280, "y": 540, "w": 220, "h": 50}
    ]
    
    uc_elements = []
    uc_views = []
    
    for a in actors:
        a_id = generate_id()
        uc_elements.append({
            "_type": "UMLActor",
            "_id": a_id,
            "_parent": {"$ref": model_id},
            "name": a["name"]
        })
        uc_views.append({
            "_type": "UMLActorView",
            "_id": generate_id(),
            "_parent": {"$ref": usecase_diag_id},
            "model": {"$ref": a_id},
            "font": "Arial;13;0",
            "left": a["x"],
            "top": a["y"],
            "width": 60,
            "height": 85
        })
        
    for u in use_cases:
        u_id = generate_id()
        uc_elements.append({
            "_type": "UMLUseCase",
            "_id": u_id,
            "_parent": {"$ref": model_id},
            "name": u["name"]
        })
        uc_views.append({
            "_type": "UMLUseCaseView",
            "_id": generate_id(),
            "_parent": {"$ref": usecase_diag_id},
            "model": {"$ref": u_id},
            "font": "Arial;13;0",
            "left": u["x"],
            "top": u["y"],
            "width": u["w"],
            "height": u["h"]
        })
        
    usecase_diagram = {
        "_type": "UMLUseCaseDiagram",
        "_id": usecase_diag_id,
        "_parent": {"$ref": model_id},
        "name": "DURGAM_UseCase_Diagram",
        "ownedViews": uc_views
    }
    
    # ROOT MODEL
    project_doc = {
        "_type": "Project",
        "_id": project_id,
        "name": "PROJECT_DURGAM_SIH_2026",
        "ownedElements": [
            {
                "_type": "UMLModel",
                "_id": model_id,
                "_parent": {"$ref": project_id},
                "name": "DURGAM_Architecture_Model",
                "ownedElements": uml_classes + uc_elements + [class_diagram, usecase_diagram]
            }
        ]
    }
    
    with open("DURGAM_STARUML_PROJECT.mdj", "w", encoding="utf-8") as f:
        json.dump(project_doc, f, indent=2)
        
    print("[+] Generated DURGAM_STARUML_PROJECT.mdj (Native StarUML Project)")

def create_plantuml_suite():
    puml_content = """@startuml DURGAM_System_Design_Suite

skinparam backgroundColor #0d1117
skinparam defaultFontName Arial
skinparam defaultFontSize 12
skinparam roundCorner 8
skinparam shadowing true

skinparam class {
    BackgroundColor #161b22
    ArrowColor #58a6ff
    BorderColor #30363d
    FontColor #c9d1d9
    HeaderBackgroundColor #21262d
}

skinparam sequence {
    ActorBackgroundColor #238636
    ActorBorderColor #2ea043
    ActorFontColor #ffffff
    ParticipantBackgroundColor #161b22
    ParticipantBorderColor #58a6ff
    ParticipantFontColor #58a6ff
    LifeLineBorderColor #388bfd
    ArrowColor #58a6ff
    FontColor #c9d1d9
}

' ==========================================
' 1. SEQUENCE DIAGRAM
' ==========================================
newpage Real-Time Interception Sequence Diagram

autonumber
actor "Citizen / Victim" as Victim #238636
participant "NCRP 1930 Gateway" as NCRP #161b22
participant "FastAPI Ingestion Engine" as Ingest #161b22
participant "GNN Mule Graph Engine" as Graph #161b22
participant "Spatiotemporal KDE AI" as AI #161b22
participant "PostgreSQL + PostGIS" as DB #161b22
participant "Polygon Smart Contract" as Web3 #8957e5
participant "NPCI / Bank Micro-Hold" as Bank #da3633
participant "Police PCR Van CAD" as Police #238636

Victim -> NCRP: 1. Reports ₹15 Lakh Digital Arrest Scam
NCRP -> Ingest: 2. POST /api/v1/complaints/ingest (Webhook)
activate Ingest
Ingest -> DB: 3. Store Sanitized Complaint & Mask PII
Ingest -> Graph: 4. Trigger Multi-Hop Graph Traversal
activate Graph
Graph -> DB: 5. Query 3-7 Hop Layering Transactions
Graph --> AI: 6. Yield Layered Mule Nodes & Velocity Vector
deactivate Graph

activate AI
AI -> DB: 7. Query Candidate ATMs within Spatial Bandwidth
AI -> AI: 8. Compute Spatiotemporal Probability P(ATM | Δt)
AI --> Ingest: 9. Output Top 3 Predicted ATMs (Risk > 88%)
deactivate AI

par Sub-Second Parallel Execution (< 500ms)
    Ingest -> Web3: 10. registerEvidence(SHA256, TopATM, Confidence)
    Ingest -> Bank: 11. POST /api/v1/bank/micro-hold (30-Min Hold)
    Ingest -> Police: 12. Push Geo-Fenced Alert (Telegram / ERSS 112)
end
deactivate Ingest

Police -> Police: 13. 1-Tap Google Maps Navigation to Target ATM
Police -> Ingest: 14. POST /api/v1/interceptions/update (SECURED)
Ingest -> Web3: 15. updateInterceptionStatus(ComplaintID, SUCCESS)
Web3 --> Police: 16. BSA Sec 63 Immutable Block Confirmed

' ==========================================
' 2. CLASS DIAGRAM
' ==========================================
newpage Domain Class Diagram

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

CitizenComplaint "1" *-- "many" TransactionHop : traces
TransactionHop "many" --> "1" MuleAccount : flows_to
CitizenComplaint "1" --> "1" SpatiotemporalPrediction : computes
SpatiotemporalPrediction "many" --> "1" AtmNode : targets
CitizenComplaint "1" --> "1" BlockchainEvidenceRecord : notarized_by
SpatiotemporalPrediction "1" --> "1" PatrolUnit : dispatches

@enduml
"""
    with open("DURGAM_PLANTUML_DIAGRAMS.puml", "w", encoding="utf-8") as f:
        f.write(puml_content)
    print("[+] Generated DURGAM_PLANTUML_DIAGRAMS.puml (PlantUML Suite for StarUML)")

if __name__ == '__main__':
    build_staruml_mdj()
    create_plantuml_suite()
