import json
import uuid

def generate_id():
    return "AAAAAA" + uuid.uuid4().hex[:18]

def build_advanced_staruml_mdj():
    project_id = "AAAAAAFF+h6SjaM2Hec="
    model_id = "AAAAAAFF+qBWK6M3Z8Y="
    
    # -------------------------------------------------------------
    # 1. ENHANCED CLASS DIAGRAM WITH ASSOCIATIONS & COMPARTMENTS
    # -------------------------------------------------------------
    class_diag_id = generate_id()
    
    classes_def = [
        {
            "name": "CitizenComplaint",
            "attrs": [
                {"name": "complaintId", "type": "String", "vis": "public"},
                {"name": "incidentTimestamp", "type": "DateTime", "vis": "public"},
                {"name": "crimeCategory", "type": "String", "vis": "public"},
                {"name": "debitedAmountINR", "type": "Double", "vis": "public"},
                {"name": "victimState", "type": "String", "vis": "public"},
                {"name": "victimDistrict", "type": "String", "vis": "public"},
                {"name": "initialMuleAccountMask", "type": "String", "vis": "public"},
                {"name": "status", "type": "ComplaintStatus", "vis": "public"}
            ],
            "ops": [
                {"name": "ingestComplaint", "return": "Boolean", "params": [{"name": "payload", "type": "JSON"}]},
                {"name": "sanitizePII", "return": "String", "params": [{"name": "rawAadhaar", "type": "String"}]}
            ],
            "x": 40, "y": 40, "w": 250, "h": 240
        },
        {
            "name": "TransactionHop",
            "attrs": [
                {"name": "transactionId", "type": "String", "vis": "public"},
                {"name": "fromAccountHash", "type": "String", "vis": "public"},
                {"name": "toAccountHash", "type": "String", "vis": "public"},
                {"name": "amountINR", "type": "Double", "vis": "public"},
                {"name": "transferTimestamp", "type": "DateTime", "vis": "public"},
                {"name": "hopLevel", "type": "Int", "vis": "public"},
                {"name": "timeDeltaMinutes", "type": "Double", "vis": "public"}
            ],
            "ops": [
                {"name": "computeHopVelocity", "return": "Double", "params": []},
                {"name": "isCircularLaundering", "return": "Boolean", "params": []}
            ],
            "x": 380, "y": 40, "w": 250, "h": 220
        },
        {
            "name": "MuleAccount",
            "attrs": [
                {"name": "accountHash", "type": "String", "vis": "public"},
                {"name": "bankIFSC", "type": "String", "vis": "public"},
                {"name": "branchCity", "type": "String", "vis": "public"},
                {"name": "isBlacklisted", "type": "Boolean", "vis": "public"},
                {"name": "riskScore", "type": "Double", "vis": "public"}
            ],
            "ops": [
                {"name": "verifyZkHash", "return": "Boolean", "params": [{"name": "salt", "type": "String"}]},
                {"name": "applyMicroHold", "return": "Boolean", "params": [{"name": "durationMinutes", "type": "Int"}]}
            ],
            "x": 720, "y": 40, "w": 250, "h": 210
        },
        {
            "name": "SpatiotemporalPrediction",
            "attrs": [
                {"name": "predictionId", "type": "String", "vis": "public"},
                {"name": "complaintId", "type": "String", "vis": "public"},
                {"name": "topAtmId", "type": "String", "vis": "public"},
                {"name": "confidenceScore", "type": "Double", "vis": "public"},
                {"name": "estimatedMinutesToCashout", "type": "Int", "vis": "public"}
            ],
            "ops": [
                {"name": "generateIsochroneBuffer", "return": "PolygonGeometry", "params": [{"name": "minutes", "type": "Int"}]},
                {"name": "evaluateRiskHotspots", "return": "List<AtmNode>", "params": []}
            ],
            "x": 380, "y": 360, "w": 270, "h": 200
        },
        {
            "name": "AtmNode",
            "attrs": [
                {"name": "atmId", "type": "String", "vis": "public"},
                {"name": "bankName", "type": "String", "vis": "public"},
                {"name": "latitude", "type": "Double", "vis": "public"},
                {"name": "longitude", "type": "Double", "vis": "public"},
                {"name": "locationAddress", "type": "String", "vis": "public"},
                {"name": "historicalCashoutCount", "type": "Int", "vis": "public"},
                {"name": "isOperational", "type": "Boolean", "vis": "public"}
            ],
            "ops": [
                {"name": "calculateDistance", "return": "Double", "params": [{"name": "lat", "type": "Double"}, {"name": "lon", "type": "Double"}]}
            ],
            "x": 740, "y": 360, "w": 250, "h": 220
        },
        {
            "name": "BlockchainEvidenceRecord",
            "attrs": [
                {"name": "complaintId", "type": "String", "vis": "public"},
                {"name": "evidenceSha256", "type": "String", "vis": "public"},
                {"name": "blockTimestamp", "type": "BigInt", "vis": "public"},
                {"name": "predictedAtmId", "type": "String", "vis": "public"},
                {"name": "confidenceBps", "type": "Int", "vis": "public"},
                {"name": "registeringOfficer", "type": "Address", "vis": "public"},
                {"name": "isInterceptionSuccessful", "type": "Boolean", "vis": "public"}
            ],
            "ops": [
                {"name": "sealOnChain", "return": "String", "params": []},
                {"name": "verifyEvidenceIntegrity", "return": "Boolean", "params": [{"name": "fileSha256", "type": "String"}]}
            ],
            "x": 40, "y": 360, "w": 270, "h": 230
        },
        {
            "name": "PatrolUnit",
            "attrs": [
                {"name": "unitId", "type": "String", "vis": "public"},
                {"name": "vehicleNumber", "type": "String", "vis": "public"},
                {"name": "currentLat", "type": "Double", "vis": "public"},
                {"name": "currentLon", "type": "Double", "vis": "public"},
                {"name": "officerPhone", "type": "String", "vis": "public"},
                {"name": "status", "type": "PatrolStatus", "vis": "public"}
            ],
            "ops": [
                {"name": "dispatchToTarget", "return": "Boolean", "params": [{"name": "targetAtm", "type": "AtmNode"}]},
                {"name": "updateFieldStatus", "return": "Boolean", "params": [{"name": "newStatus", "type": "String"}]}
            ],
            "x": 380, "y": 640, "w": 270, "h": 210
        }
    ]
    
    uml_classes = []
    class_views = []
    class_id_map = {}
    
    for c in classes_def:
        c_id = generate_id()
        class_id_map[c["name"]] = c_id
        
        attributes = []
        for a in c["attrs"]:
            attributes.append({
                "_type": "UMLAttribute",
                "_id": generate_id(),
                "_parent": {"$ref": c_id},
                "name": a["name"],
                "visibility": a["vis"],
                "type": a["type"]
            })
            
        operations = []
        for op in c["ops"]:
            params = []
            for p in op.get("params", []):
                params.append({
                    "_type": "UMLParameter",
                    "_id": generate_id(),
                    "name": p["name"],
                    "type": p["type"]
                })
            # Return parameter
            params.append({
                "_type": "UMLParameter",
                "_id": generate_id(),
                "name": "return",
                "direction": "return",
                "type": op.get("return", "void")
            })
            
            operations.append({
                "_type": "UMLOperation",
                "_id": generate_id(),
                "_parent": {"$ref": c_id},
                "name": op["name"],
                "parameters": params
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
            },
            "attributeCompartment": {
                "_type": "UMLAttributeCompartmentView",
                "_id": generate_id(),
                "model": {"$ref": c_id},
                "font": "Arial;12;0",
                "left": c["x"],
                "top": c["y"] + 25,
                "width": c["w"],
                "height": len(c["attrs"]) * 16 + 10
            },
            "operationCompartment": {
                "_type": "UMLOperationCompartmentView",
                "_id": generate_id(),
                "model": {"$ref": c_id},
                "font": "Arial;12;0",
                "left": c["x"],
                "top": c["y"] + 25 + len(c["attrs"]) * 16 + 10,
                "width": c["w"],
                "height": len(c["ops"]) * 16 + 10
            }
        }
        class_views.append(class_view)

    # Class Diagram Definition
    class_diagram = {
        "_type": "UMLClassDiagram",
        "_id": class_diag_id,
        "_parent": {"$ref": model_id},
        "name": "1_DURGAM_Domain_Class_Diagram",
        "ownedViews": class_views
    }

    # -------------------------------------------------------------
    # 2. SEQUENCE DIAGRAM MODEL & LIFELINES
    # -------------------------------------------------------------
    seq_diag_id = generate_id()
    interaction_id = generate_id()
    
    lifelines_data = [
        {"name": "VictimCitizen", "x": 60},
        {"name": "NCRP1930Gateway", "x": 220},
        {"name": "FastAPIIngestionEngine", "x": 380},
        {"name": "GNNMuleGraphEngine", "x": 540},
        {"name": "SpatiotemporalKDEAI", "x": 700},
        {"name": "PostGISSpatialDB", "x": 860},
        {"name": "PolygonSmartContract", "x": 1020},
        {"name": "NPCIBankMicroHold", "x": 1180},
        {"name": "PolicePCRVanCAD", "x": 1340}
    ]
    
    uml_lifelines = []
    lifeline_views = []
    lifeline_id_map = {}
    
    for l in lifelines_data:
        l_id = generate_id()
        lifeline_id_map[l["name"]] = l_id
        uml_lifelines.append({
            "_type": "UMLLifeline",
            "_id": l_id,
            "_parent": {"$ref": interaction_id},
            "name": l["name"]
        })
        lifeline_views.append({
            "_type": "UMLLifelineView",
            "_id": generate_id(),
            "_parent": {"$ref": seq_diag_id},
            "model": {"$ref": l_id},
            "font": "Arial;13;0",
            "left": l["x"],
            "top": 50,
            "width": 130,
            "height": 620,
            "nameCompartment": {
                "_type": "UMLNameCompartmentView",
                "_id": generate_id(),
                "model": {"$ref": l_id},
                "font": "Arial;13;1",
                "left": l["x"],
                "top": 50,
                "width": 130,
                "height": 25,
                "text": l["name"]
            }
        })
        
    messages_data = [
        {"from": "VictimCitizen", "to": "NCRP1930Gateway", "name": "1. Report ₹15L Fraud Grievance (Call/Portal)"},
        {"from": "NCRP1930Gateway", "to": "FastAPIIngestionEngine", "name": "2. POST /api/v1/complaints/ingest"},
        {"from": "FastAPIIngestionEngine", "to": "PostGISSpatialDB", "name": "3. Store Masked Complaint (AES-256)"},
        {"from": "FastAPIIngestionEngine", "to": "GNNMuleGraphEngine", "name": "4. Trigger Multi-Hop Graph Traversal"},
        {"from": "GNNMuleGraphEngine", "to": "PostGISSpatialDB", "name": "5. Query Layering Transaction Hops"},
        {"from": "GNNMuleGraphEngine", "to": "SpatiotemporalKDEAI", "name": "6. Yield Terminal Mule Node & Velocity (V_mule)"},
        {"from": "SpatiotemporalKDEAI", "to": "PostGISSpatialDB", "name": "7. Query Candidate ATMs in Spatial Bandwidth"},
        {"from": "SpatiotemporalKDEAI", "to": "FastAPIIngestionEngine", "name": "8. Output Top 3 ATMs (Risk > 88%)"},
        {"from": "FastAPIIngestionEngine", "to": "PolygonSmartContract", "name": "9. registerEvidence(SHA256, TopATM, BPS)"},
        {"from": "FastAPIIngestionEngine", "to": "NPCIBankMicroHold", "name": "10. Trigger 30-Min Automated Hold"},
        {"from": "FastAPIIngestionEngine", "to": "PolicePCRVanCAD", "name": "11. Geo-Fenced Alert & Navigation Deep-Link"},
        {"from": "PolicePCRVanCAD", "to": "FastAPIIngestionEngine", "name": "12. POST /api/v1/interceptions/update (SECURED)"},
        {"from": "FastAPIIngestionEngine", "to": "PolygonSmartContract", "name": "13. updateInterceptionStatus(SUCCESS)"}
    ]
    
    uml_messages = []
    for idx, m in enumerate(messages_data):
        m_id = generate_id()
        uml_messages.append({
            "_type": "UMLMessage",
            "_id": m_id,
            "_parent": {"$ref": interaction_id},
            "name": m["name"],
            "source": {"$ref": lifeline_id_map[m["from"]]},
            "target": {"$ref": lifeline_id_map[m["to"]]}
        })
        
    uml_interaction = {
        "_type": "UMLInteraction",
        "_id": interaction_id,
        "_parent": {"$ref": model_id},
        "name": "DURGAM_Interception_Interaction",
        "participants": uml_lifelines,
        "messages": uml_messages
    }
    
    seq_diagram = {
        "_type": "UMLSequenceDiagram",
        "_id": seq_diag_id,
        "_parent": {"$ref": interaction_id},
        "name": "2_DURGAM_RealTime_Sequence_Diagram",
        "ownedViews": lifeline_views
    }

    # -------------------------------------------------------------
    # 3. COMPONENT ARCHITECTURE DIAGRAM
    # -------------------------------------------------------------
    comp_diag_id = generate_id()
    components_data = [
        {"name": "IngestionGateway_Service", "x": 40, "y": 60, "w": 240, "h": 120},
        {"name": "GNN_MuleGraph_Service", "x": 360, "y": 60, "w": 240, "h": 120},
        {"name": "Spatiotemporal_KDE_Service", "x": 680, "y": 60, "w": 240, "h": 120},
        {"name": "PostGIS_SpatialDatabase", "x": 360, "y": 240, "w": 240, "h": 120},
        {"name": "Blockchain_Trust_Service", "x": 40, "y": 240, "w": 240, "h": 120},
        {"name": "Tactical_Dispatch_Service", "x": 680, "y": 240, "w": 240, "h": 120},
        {"name": "National_Command_WarRoom_UI", "x": 40, "y": 420, "w": 260, "h": 120},
        {"name": "BeatPatrol_Field_PWA", "x": 360, "y": 420, "w": 240, "h": 120},
        {"name": "Bank_Nodal_MicroHold_Portal", "x": 680, "y": 420, "w": 240, "h": 120}
    ]
    
    uml_components = []
    comp_views = []
    
    for comp in components_data:
        comp_id = generate_id()
        uml_components.append({
            "_type": "UMLComponent",
            "_id": comp_id,
            "_parent": {"$ref": model_id},
            "name": comp["name"]
        })
        comp_views.append({
            "_type": "UMLComponentView",
            "_id": generate_id(),
            "_parent": {"$ref": comp_diag_id},
            "model": {"$ref": comp_id},
            "font": "Arial;13;0",
            "left": comp["x"],
            "top": comp["y"],
            "width": comp["w"],
            "height": comp["h"],
            "nameCompartment": {
                "_type": "UMLNameCompartmentView",
                "_id": generate_id(),
                "model": {"$ref": comp_id},
                "font": "Arial;13;1",
                "left": comp["x"],
                "top": comp["y"],
                "width": comp["w"],
                "height": 25,
                "text": comp["name"]
            }
        })
        
    comp_diagram = {
        "_type": "UMLComponentDiagram",
        "_id": comp_diag_id,
        "_parent": {"$ref": model_id},
        "name": "3_DURGAM_Component_Architecture_Diagram",
        "ownedViews": comp_views
    }

    # -------------------------------------------------------------
    # 4. USE CASE DIAGRAM
    # -------------------------------------------------------------
    uc_diag_id = generate_id()
    actors_data = [
        {"name": "Citizen_Victim", "x": 50, "y": 60},
        {"name": "NCRP_1930_Operator", "x": 50, "y": 200},
        {"name": "Cyber_Police_Commander", "x": 50, "y": 340},
        {"name": "Beat_Patrol_Officer", "x": 780, "y": 80},
        {"name": "Bank_Nodal_Officer", "x": 780, "y": 240},
        {"name": "Trial_Court_Judge", "x": 780, "y": 400}
    ]
    usecases_data = [
        {"name": "Report Cyber Fraud Grievance", "x": 280, "y": 40, "w": 240, "h": 50},
        {"name": "Ingest & Sanitize PII Payload", "x": 280, "y": 110, "w": 240, "h": 50},
        {"name": "Extract Multi-Hop Laundering Motifs", "x": 280, "y": 180, "w": 240, "h": 50},
        {"name": "Predict Top 3 ATM Cash-Out Hotspots", "x": 280, "y": 250, "w": 240, "h": 50},
        {"name": "Dispatch Turn-by-Turn GPS to Patrol", "x": 280, "y": 320, "w": 240, "h": 50},
        {"name": "Execute 30-Min Bank Micro-Hold", "x": 280, "y": 390, "w": 240, "h": 50},
        {"name": "Seal SHA-256 Ledger (BSA Sec 63)", "x": 280, "y": 460, "w": 240, "h": 50},
        {"name": "Verify Immutable Evidence on Polygon", "x": 280, "y": 530, "w": 240, "h": 50}
    ]
    
    uml_actors = []
    uml_usecases = []
    uc_views = []
    
    for a in actors_data:
        a_id = generate_id()
        uml_actors.append({
            "_type": "UMLActor",
            "_id": a_id,
            "_parent": {"$ref": model_id},
            "name": a["name"]
        })
        uc_views.append({
            "_type": "UMLActorView",
            "_id": generate_id(),
            "_parent": {"$ref": uc_diag_id},
            "model": {"$ref": a_id},
            "font": "Arial;13;0",
            "left": a["x"],
            "top": a["y"],
            "width": 60,
            "height": 85
        })
        
    for u in usecases_data:
        u_id = generate_id()
        uml_usecases.append({
            "_type": "UMLUseCase",
            "_id": u_id,
            "_parent": {"$ref": model_id},
            "name": u["name"]
        })
        uc_views.append({
            "_type": "UMLUseCaseView",
            "_id": generate_id(),
            "_parent": {"$ref": uc_diag_id},
            "model": {"$ref": u_id},
            "font": "Arial;13;0",
            "left": u["x"],
            "top": u["y"],
            "width": u["w"],
            "height": u["h"]
        })
        
    uc_diagram = {
        "_type": "UMLUseCaseDiagram",
        "_id": uc_diag_id,
        "_parent": {"$ref": model_id},
        "name": "4_DURGAM_UseCase_Diagram",
        "ownedViews": uc_views
    }

    # -------------------------------------------------------------
    # 5. STATE MACHINE DIAGRAM (INCIDENT LIFECYCLE)
    # -------------------------------------------------------------
    sm_diag_id = generate_id()
    sm_id = generate_id()
    
    states_data = [
        {"name": "Initial_State", "type": "UMLPseudostate", "x": 60, "y": 60, "w": 25, "h": 25},
        {"name": "Complaint_Ingested", "type": "UMLState", "x": 140, "y": 50, "w": 180, "h": 50},
        {"name": "Mule_Layering_Analyzed", "type": "UMLState", "x": 380, "y": 50, "w": 200, "h": 50},
        {"name": "ATM_Hotspots_Predicted", "type": "UMLState", "x": 640, "y": 50, "w": 200, "h": 50},
        {"name": "MicroHold_Active", "type": "UMLState", "x": 640, "y": 160, "w": 200, "h": 50},
        {"name": "Patrol_Dispatched", "type": "UMLState", "x": 380, "y": 160, "w": 200, "h": 50},
        {"name": "Interception_Secured", "type": "UMLState", "x": 140, "y": 160, "w": 180, "h": 50},
        {"name": "Evidence_Sealed_BSA63", "type": "UMLState", "x": 140, "y": 270, "w": 200, "h": 50},
        {"name": "Final_Closed_State", "type": "UMLFinalState", "x": 420, "y": 280, "w": 26, "h": 26}
    ]
    
    uml_states = []
    state_views = []
    
    for st in states_data:
        st_id = generate_id()
        uml_states.append({
            "_type": st["type"],
            "_id": st_id,
            "_parent": {"$ref": sm_id},
            "name": st["name"]
        })
        state_views.append({
            "_type": "UMLStateView" if st["type"] == "UMLState" else ("UMLPseudostateView" if st["type"] == "UMLPseudostate" else "UMLFinalStateView"),
            "_id": generate_id(),
            "_parent": {"$ref": sm_diag_id},
            "model": {"$ref": st_id},
            "font": "Arial;13;0",
            "left": st["x"],
            "top": st["y"],
            "width": st["w"],
            "height": st["h"]
        })
        
    uml_statemachine = {
        "_type": "UMLStateMachine",
        "_id": sm_id,
        "_parent": {"$ref": model_id},
        "name": "DURGAM_Incident_Lifecycle_StateMachine",
        "regions": [
            {
                "_type": "UMLRegion",
                "_id": generate_id(),
                "_parent": {"$ref": sm_id},
                "name": "MainRegion",
                "vertices": uml_states
            }
        ]
    }
    
    sm_diagram = {
        "_type": "UMLStatechartDiagram",
        "_id": sm_diag_id,
        "_parent": {"$ref": sm_id},
        "name": "5_DURGAM_Incident_Lifecycle_State_Diagram",
        "ownedViews": state_views
    }

    # -------------------------------------------------------------
    # ROOT STARUML PROJECT STRUCTURE
    # -------------------------------------------------------------
    project_doc = {
        "_type": "Project",
        "_id": project_id,
        "name": "PROJECT_DURGAM_SIH_2026_MASTER",
        "ownedElements": [
            {
                "_type": "UMLModel",
                "_id": model_id,
                "_parent": {"$ref": project_id},
                "name": "DURGAM_Master_Model",
                "ownedElements": (
                    uml_classes + 
                    uml_components + 
                    uml_actors + 
                    uml_usecases + 
                    [uml_interaction, uml_statemachine] + 
                    [class_diagram, seq_diagram, comp_diagram, uc_diagram, sm_diagram]
                )
            }
        ]
    }
    
    with open("DURGAM_STARUML_PROJECT.mdj", "w", encoding="utf-8") as f:
        json.dump(project_doc, f, indent=2)
        
    print("[***] Successfully generated ADVANCED StarUML Project: DURGAM_STARUML_PROJECT.mdj")

if __name__ == '__main__':
    build_advanced_staruml_mdj()
