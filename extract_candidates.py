import json

with open('sih2026_all_problem_statements.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Let's write a script that inspects specific high-potential problem statements in full detail
target_ids = [
    '26184', # Cash Withdrawal Location Prediction (I4C / MHA)
    '26188', # AI-Based Fake Identity & Document Screening (I4C / MHA)
    '26189', # AI-Powered Criminal Network Analysis System (I4C / MHA)
    '26102', # MPLADS Fraud & Anomaly Detection (MoSPI)
    '26106', # Email Threat Detection, Geolocation & Forensic Intelligence (AICTE)
    '26104', # Real-time Voice Cloning Impersonation Detection (AICTE)
    '26100', # AI-Powered Bid Compliance for GeM Procurement (MoPNG)
    '26056', # Real-time Airfare Price Index via Web Scraping (MoSPI)
    '26192', # Flash Flood Prediction for Hilly Regions (Disaster Mgmt)
    '26191', # Hazard Red Zones & Carrying Capacity (Disaster Mgmt)
    '26027', # AI Railway Automatic Block Planning (Min of Railways)
    '26127', # Multi-Camera ANPR Trajectory Tracking (BEL)
    '26021', # Honey Chain Blockchain Traceability (Min of MSME)
    '26117', # Sovereign On-Prem Agentic AI Workbench (MRPL)
    '26182', # Cryptocurrency Wallet to VASP Attribution (I4C)
    '26183', # Real-time Fraud-linked Crypto Exchange ID (I4C)
    '26006', # Intelligent Freight Forecasting for Vessel Chartering (Min of Steel)
    '26009', # AI/ML and Space Tech for Manganese Reserves (Min of Steel)
    '26165'  # AI/NLP Engine for Fatal Injury Precursors (Oil India)
]

extracted = []
for ps in data:
    if ps.get('Problem Statement ID') in target_ids or any(k in ps.get('Problem Statement Title', '').lower() for k in ['forensic', 'mplads', 'gem', 'cybercrime', 'withdrawal', 'document screening', 'fake identity', 'freight', 'carrier', 'flight']):
        extracted.append(ps)

with open('shortlisted_detailed.json', 'w', encoding='utf-8') as f:
    json.dump(extracted, f, indent=2, ensure_ascii=False)

print(f"Extracted {len(extracted)} candidate problem statements for deep evaluation.")
