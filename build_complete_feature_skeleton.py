import json
import os

def create_complete_feature_skeleton():
    # Load real ATMs if available
    atms_data = []
    if os.path.exists("sample_real_atms.json"):
        with open("sample_real_atms.json", "r", encoding="utf-8") as f:
            atms_data = json.load(f)[:50]
    
    # Load complaints if available
    complaints_data = []
    if os.path.exists("sample_ncrp_complaints.json"):
        with open("sample_ncrp_complaints.json", "r", encoding="utf-8") as f:
            complaints_data = json.load(f)[:10]

    html_code = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>PROJECT DURGAM — Complete Operational Feature Skeleton</title>
<!-- Google Fonts -->
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&family=Orbitron:wght@600;800&display=swap" rel="stylesheet">
<!-- Leaflet Maps CSS -->
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<!-- Lucide Icons -->
<script src="https://unpkg.com/lucide@latest"></script>
<style>
    :root {{
        --bg-canvas: #060911;
        --panel-bg: rgba(13, 19, 33, 0.90);
        --panel-border: rgba(51, 65, 85, 0.6);
        --accent-cyan: #38bdf8;
        --accent-blue: #0284c7;
        --threat-red: #ef4444;
        --warning-amber: #f59e0b;
        --tactical-green: #10b981;
        --blockchain-purple: #a855f7;
        --text-primary: #f8fafc;
        --text-secondary: #94a3b8;
        --text-muted: #64748b;
    }}
    * {{
        box-sizing: border-box;
        margin: 0;
        padding: 0;
    }}
    body {{
        font-family: 'Inter', -apple-system, sans-serif;
        background-color: var(--bg-canvas);
        color: var(--text-primary);
        height: 100vh;
        overflow: hidden;
        display: flex;
        flex-direction: column;
    }}

    /* TOP GLOBAL NAVIGATION */
    header.top-nav {{
        height: 56px;
        background: rgba(10, 15, 29, 0.98);
        border-bottom: 1px solid var(--panel-border);
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 20px;
        backdrop-filter: blur(12px);
        z-index: 1000;
    }}
    .brand-section {{
        display: flex;
        align-items: center;
        gap: 12px;
    }}
    .brand-logo {{
        width: 32px;
        height: 32px;
        background: linear-gradient(135deg, #0284c7, #1e3a8a);
        border: 1px solid var(--accent-cyan);
        border-radius: 6px;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 0 12px rgba(56, 189, 248, 0.3);
    }}
    .brand-title {{
        font-family: 'Orbitron', sans-serif;
        font-size: 16px;
        font-weight: 800;
        letter-spacing: 1px;
        color: #fff;
    }}
    .nav-tabs {{
        display: flex;
        gap: 6px;
        background: rgba(15, 23, 42, 0.8);
        padding: 4px;
        border-radius: 8px;
        border: 1px solid var(--panel-border);
    }}
    .tab-btn {{
        background: transparent;
        border: none;
        color: var(--text-secondary);
        padding: 6px 14px;
        border-radius: 6px;
        font-size: 12px;
        font-weight: 600;
        cursor: pointer;
        display: flex;
        align-items: center;
        gap: 6px;
        transition: all 0.2s;
    }}
    .tab-btn.active, .tab-btn:hover {{
        background: var(--accent-blue);
        color: #fff;
    }}
    .sim-controls {{
        display: flex;
        align-items: center;
        gap: 10px;
    }}
    .btn-sim {{
        background: linear-gradient(135deg, #dc2626, #991b1b);
        border: 1px solid rgba(239, 68, 68, 0.6);
        color: #fff;
        padding: 6px 14px;
        border-radius: 6px;
        font-size: 12px;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
        cursor: pointer;
        display: flex;
        align-items: center;
        gap: 6px;
        box-shadow: 0 0 10px rgba(239, 68, 68, 0.4);
    }}

    /* MAIN CONTAINER FOR MULTIPLE VIEWS */
    #main-viewport {{
        flex: 1;
        position: relative;
        overflow: hidden;
    }}
    .view-panel {{
        position: absolute;
        inset: 0;
        display: none;
        padding: 12px;
        gap: 12px;
    }}
    .view-panel.active {{
        display: flex;
    }}

    /* VIEW 1: WAR ROOM */
    .left-col {{ width: 340px; display: flex; flex-direction: column; gap: 12px; }}
    .center-col {{ flex: 1; display: flex; flex-direction: column; gap: 12px; position: relative; }}
    .right-col {{ width: 380px; display: flex; flex-direction: column; gap: 12px; }}
    
    .panel-card {{
        background: var(--panel-bg);
        border: 1px solid var(--panel-border);
        border-radius: 10px;
        display: flex;
        flex-direction: column;
        overflow: hidden;
        backdrop-filter: blur(12px);
    }}
    .panel-header {{
        padding: 10px 14px;
        background: rgba(15, 23, 42, 0.7);
        border-bottom: 1px solid var(--panel-border);
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 12px;
        font-weight: 700;
        color: var(--accent-cyan);
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    .queue-list {{
        flex: 1;
        overflow-y: auto;
        padding: 8px;
        display: flex;
        flex-direction: column;
        gap: 8px;
    }}
    .queue-item {{
        background: rgba(15, 23, 42, 0.6);
        border: 1px solid var(--panel-border);
        border-radius: 6px;
        padding: 10px;
        cursor: pointer;
        transition: all 0.2s;
    }}
    .queue-item.active, .queue-item:hover {{
        background: rgba(30, 41, 59, 0.8);
        border-color: var(--accent-cyan);
    }}
    .queue-item.critical {{ border-left: 3px solid var(--threat-red); }}
    .queue-item.warning {{ border-left: 3px solid var(--warning-amber); }}

    /* MAP CONTAINER */
    #leaflet-map {{
        flex: 1;
        border-radius: 10px;
        background: #0b1120;
        z-index: 1;
    }}

    /* GNN MONEY TRAIL CANVAS */
    .trail-canvas-box {{
        background: #090e1a;
        border: 1px solid var(--panel-border);
        border-radius: 8px;
        padding: 12px;
        display: flex;
        flex-direction: column;
        gap: 8px;
    }}
    .node-row {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 6px 10px;
        background: rgba(15, 23, 42, 0.6);
        border-radius: 6px;
        font-size: 11px;
        font-family: 'JetBrains Mono', monospace;
    }}

    /* ACTION BUTTONS */
    .action-btn-group {{
        display: flex;
        flex-direction: column;
        gap: 8px;
        margin-top: auto;
        padding: 12px;
    }}
    .btn-act {{
        padding: 10px;
        border-radius: 6px;
        font-size: 12px;
        font-weight: 700;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 6px;
        border: none;
        text-transform: uppercase;
    }}
    .btn-act.red {{ background: #dc2626; color: #fff; }}
    .btn-act.blue {{ background: rgba(2, 132, 199, 0.3); color: var(--accent-cyan); border: 1px solid var(--accent-blue); }}
    .btn-act.purple {{ background: rgba(168, 85, 247, 0.2); color: #d8b4fe; border: 1px solid #9333ea; }}

    /* VIEW 2: POLICE BEAT PATROL PWA */
    .mobile-simulator-frame {{
        max-width: 420px;
        margin: 0 auto;
        height: 100%;
        background: #090e1a;
        border: 2px solid var(--panel-border);
        border-radius: 24px;
        display: flex;
        flex-direction: column;
        overflow: hidden;
        box-shadow: 0 0 30px rgba(0,0,0,0.8);
    }}
    .mobile-top-bar {{
        background: #0f172a;
        padding: 12px 16px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid var(--panel-border);
    }}
    .mobile-content {{
        flex: 1;
        overflow-y: auto;
        padding: 16px;
        display: flex;
        flex-direction: column;
        gap: 16px;
    }}

    /* VIEW 3: BANK NODAL PORTAL */
    .bank-grid {{
        width: 100%;
        height: 100%;
        display: flex;
        flex-direction: column;
        gap: 16px;
    }}
    .table-container {{
        flex: 1;
        overflow: auto;
        background: var(--panel-bg);
        border: 1px solid var(--panel-border);
        border-radius: 10px;
    }}
    table.data-table {{
        width: 100%;
        border-collapse: collapse;
        font-size: 12px;
        text-align: left;
    }}
    table.data-table th {{
        background: #0f172a;
        color: var(--accent-cyan);
        padding: 10px 14px;
        border-bottom: 1px solid var(--panel-border);
        font-weight: 600;
    }}
    table.data-table td {{
        padding: 10px 14px;
        border-bottom: 1px solid rgba(51, 65, 85, 0.4);
        color: var(--text-secondary);
        font-family: 'JetBrains Mono', monospace;
    }}
    table.data-table tr:hover {{
        background: rgba(30, 41, 59, 0.4);
    }}

    /* VIEW 4: BLOCKCHAIN EXPLORER */
    .chain-container {{
        width: 100%;
        height: 100%;
        display: flex;
        flex-direction: column;
        gap: 16px;
        overflow-y: auto;
    }}
    .block-card {{
        background: var(--panel-bg);
        border: 1px solid rgba(168, 85, 247, 0.4);
        border-radius: 10px;
        padding: 16px;
        display: flex;
        flex-direction: column;
        gap: 8px;
    }}
</style>
</head>
<body>

<!-- TOP NAV BAR -->
<header class="top-nav">
    <div class="brand-section">
        <div class="brand-logo">
            <i data-lucide="shield-alert" style="color: #38bdf8; width: 18px; height: 18px;"></i>
        </div>
        <div>
            <div class="brand-title">PROJECT DURGAM</div>
        </div>
    </div>

    <!-- VIEW SWITCHER TABS -->
    <div class="nav-tabs">
        <button class="tab-btn active" onclick="switchView('view-warroom', this)">
            <i data-lucide="monitor" style="width: 14px; height: 14px;"></i>
            <span>1. Command War Room</span>
        </button>
        <button class="tab-btn" onclick="switchView('view-police', this)">
            <i data-lucide="smartphone" style="width: 14px; height: 14px;"></i>
            <span>2. Beat Patrol PWA</span>
        </button>
        <button class="tab-btn" onclick="switchView('view-bank', this)">
            <i data-lucide="building" style="width: 14px; height: 14px;"></i>
            <span>3. Bank Micro-Hold</span>
        </button>
        <button class="tab-btn" onclick="switchView('view-blockchain', this)">
            <i data-lucide="link" style="width: 14px; height: 14px;"></i>
            <span>4. BSA 63 Evidence Ledger</span>
        </button>
    </div>

    <div class="sim-controls">
        <button class="btn-sim" onclick="runLiveCyberSimulation()">
            <i data-lucide="play" style="width: 14px; height: 14px;"></i>
            <span>⚡ PLAY LIVE CRIME SIMULATION</span>
        </button>
    </div>
</header>

<!-- MAIN VIEWPORT CONTAINER -->
<div id="main-viewport">

    <!-- ============================================================== -->
    <!-- VIEW 1: NATIONAL COMMAND WAR ROOM -->
    <!-- ============================================================== -->
    <div class="view-panel active" id="view-warroom">
        <!-- LEFT: QUEUE -->
        <div class="left-col panel-card">
            <div class="panel-header">
                <span>Active 1930 Live Queue</span>
                <span style="font-family:'JetBrains Mono'; font-size:10px; color:#38bdf8;" id="active-queue-count">4 INCIDENTS</span>
            </div>
            <div class="queue-list" id="warroom-queue">
                <!-- CARD 1 -->
                <div class="queue-item critical active" onclick="loadIncident(0)">
                    <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                        <span style="font-family:'JetBrains Mono'; font-weight:700; font-size:11px; color:#fff;">NCRP-2026-884920</span>
                        <span style="color:#ef4444; font-family:'JetBrains Mono'; font-weight:700; font-size:10px;">⏱️ 18m 42s</span>
                    </div>
                    <div style="font-size:11px; color:#94a3b8; margin-bottom:4px;">Digital Arrest &bull; Senior Citizen Extortion</div>
                    <div style="display:flex; justify-content:space-between; font-size:10px; color:#64748b;">
                        <span>Loss: <strong style="color:#fff;">₹15,00,000</strong></span>
                        <span style="color:#ef4444; font-weight:700;">Taoru SBI (89.4%)</span>
                    </div>
                </div>

                <!-- CARD 2 -->
                <div class="queue-item warning" onclick="loadIncident(1)">
                    <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                        <span style="font-family:'JetBrains Mono'; font-weight:700; font-size:11px; color:#fff;">NCRP-2026-884891</span>
                        <span style="color:#f59e0b; font-family:'JetBrains Mono'; font-weight:700; font-size:10px;">⏱️ 31m 10s</span>
                    </div>
                    <div style="font-size:11px; color:#94a3b8; margin-bottom:4px;">Telegram VIP Task &bull; QR Layering</div>
                    <div style="display:flex; justify-content:space-between; font-size:10px; color:#64748b;">
                        <span>Loss: <strong style="color:#fff;">₹4,50,000</strong></span>
                        <span style="color:#f59e0b; font-weight:700;">Nuh Bypass (64.2%)</span>
                    </div>
                </div>

                <!-- CARD 3 -->
                <div class="queue-item" onclick="loadIncident(2)">
                    <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                        <span style="font-family:'JetBrains Mono'; font-weight:700; font-size:11px; color:#fff;">NCRP-2026-884812</span>
                        <span style="color:#38bdf8; font-family:'JetBrains Mono'; font-weight:700; font-size:10px;">⏱️ 44m 05s</span>
                    </div>
                    <div style="font-size:11px; color:#94a3b8; margin-bottom:4px;">Chinese Loan App &bull; Extortion Ring</div>
                    <div style="display:flex; justify-content:space-between; font-size:10px; color:#64748b;">
                        <span>Loss: <strong style="color:#fff;">₹2,80,000</strong></span>
                        <span style="color:#38bdf8; font-weight:700;">Deoghar CSP (42.1%)</span>
                    </div>
                </div>
            </div>
        </div>

        <!-- CENTER: MAP -->
        <div class="center-col panel-card">
            <div class="panel-header">
                <span>Spatiotemporal Predictive GIS Map</span>
                <span style="color:#10b981; font-family:'JetBrains Mono'; font-size:10px;">🟢 196 REAL ATMS LOADED</span>
            </div>
            <div id="leaflet-map"></div>
        </div>

        <!-- RIGHT: GNN & ACTIONS -->
        <div class="right-col panel-card">
            <div class="panel-header">
                <span>GNN Money Trail &amp; Actions</span>
                <span style="color:#ef4444; font-family:'JetBrains Mono'; font-size:10px;">RISK: 89.4%</span>
            </div>
            <div style="padding:12px; display:flex; flex-direction:column; gap:12px; overflow-y:auto;">
                <div class="trail-canvas-box" id="trail-box">
                    <div class="node-row" style="border-left: 3px solid #38bdf8;">
                        <span>👤 Victim (Gurugram)</span>
                        <span style="color:#38bdf8;">-₹15,00,000</span>
                    </div>
                    <div style="text-align:center; color:#64748b; font-size:10px;">↓ RTGS Micro-Hop (2 mins)</div>
                    <div class="node-row" style="border-left: 3px solid #f59e0b;">
                        <span>🏦 Mule L1 (Axis Surat)</span>
                        <span style="color:#f59e0b;">₹15,00,000</span>
                    </div>
                    <div style="text-align:center; color:#64748b; font-size:10px;">↓ Fan-Out UPI Splitting (4 mins)</div>
                    <div class="node-row" style="border-left: 3px solid #f59e0b;">
                        <span>🏦 Mule L2 (HDFC Taoru)</span>
                        <span style="color:#f59e0b;">₹7,50,000 (x2)</span>
                    </div>
                    <div style="text-align:center; color:#64748b; font-size:10px;">↓ Terminal Card Issued</div>
                    <div class="node-row" style="border-left: 3px solid #ef4444; background: rgba(239,68,68,0.15);">
                        <span>📍 Target: Taoru SBI ATM</span>
                        <span style="color:#ef4444; font-weight:700;">89.4% PROB</span>
                    </div>
                </div>

                <div class="action-btn-group">
                    <button class="btn-act red" onclick="alert('🚨 PCR PATROL DISPATCHED!\\n\\nTurn-by-turn navigation pushed to Haryana Police PCR Van 14 (1.2 km away).')">
                        <i data-lucide="radio" style="width:14px; height:14px;"></i> Dispatch Nearest PCR Van 14
                    </button>
                    <button class="btn-act blue" onclick="alert('❄️ SUB-SECOND MICRO-HOLD EXECUTED!\\n\\n30-Minute freeze initiated across beneficiary cards via NPCI / Bank switch.')">
                        <i data-lucide="lock" style="width:14px; height:14px;"></i> Trigger 30-Min Bank Hold
                    </button>
                    <button class="btn-act purple" onclick="alert('📜 BSA SECTION 63 DOSSIER GENERATED!\\n\\nImmutable SHA-256 evidence certificate sealed on Polygon Amoy Block #492810.')">
                        <i data-lucide="download" style="width:14px; height:14px;"></i> Export Section 63 BSA Dossier
                    </button>
                </div>
            </div>
        </div>
    </div>

    <!-- ============================================================== -->
    <!-- VIEW 2: BEAT PATROL FIELD APP (MOBILE PWA SKELETON) -->
    <!-- ============================================================== -->
    <div class="view-panel" id="view-police">
        <div class="mobile-simulator-frame">
            <div class="mobile-top-bar">
                <div style="display:flex; align-items:center; gap:8px;">
                    <i data-lucide="shield" style="color:#38bdf8; width:16px; height:16px;"></i>
                    <span style="font-size:12px; font-weight:700; color:#fff;">DURGAM PATROL CAD</span>
                </div>
                <span style="font-size:10px; font-family:'JetBrains Mono'; color:#10b981;">UNIT 14 (ACTIVE)</span>
            </div>
            <div class="mobile-content">
                <div style="background:rgba(220,38,38,0.15); border:1px solid #ef4444; border-radius:12px; padding:14px;">
                    <div style="display:flex; justify-content:space-between; margin-bottom:6px;">
                        <span style="background:#ef4444; color:#fff; font-size:10px; font-weight:800; padding:2px 6px; border-radius:4px;">PRIORITY 1 INTERCEPT</span>
                        <span style="color:#ef4444; font-family:'JetBrains Mono'; font-weight:700; font-size:11px;">ETA: 3 MINS</span>
                    </div>
                    <h3 style="font-size:15px; color:#fff; margin-bottom:4px;">Taoru SBI ATM Kiosk</h3>
                    <p style="font-size:12px; color:#cbd5e1; margin-bottom:10px;">Main Market, Opposite Taoru Bus Stand, Nuh</p>
                    <div style="display:flex; justify-content:space-between; font-size:11px; color:#94a3b8;">
                        <span>Suspect Mule: <strong>12 Cloned Cards</strong></span>
                        <span>Stolen Amount: <strong style="color:#38bdf8;">₹15,00,000</strong></span>
                    </div>
                </div>

                <button class="btn-act red" style="padding:14px; font-size:13px;" onclick="window.open('https://maps.google.com/?q=28.2568,76.9534', '_blank')">
                    <i data-lucide="navigation" style="width:16px; height:16px;"></i> 1-Tap Google Maps Navigation
                </button>

                <div style="display:flex; flex-direction:column; gap:8px;">
                    <span style="font-size:11px; font-weight:700; color:#94a3b8; text-transform:uppercase;">Field Action Status:</span>
                    <button class="btn-act blue" onclick="alert('📍 STATUS UPDATED: Patrol Unit 14 has arrived on-site at Taoru SBI ATM.')">
                        [ 📍 ARRIVED ON-SITE ]
                    </button>
                    <button class="btn-act blue" onclick="alert('👮 STATUS UPDATED: Suspect mule runner detained with physical debit cards.')">
                        [ 👮 SUSPECT DETAINED ]
                    </button>
                    <button class="btn-act red" style="background:#059669;" onclick="alert('🛡️ STATUS UPDATED: ATM secured. Cash recovery confirmed 100%.')">
                        [ 🛡️ ATM SECURED / RECOVERED ]
                    </button>
                </div>
            </div>
        </div>
    </div>

    <!-- ============================================================== -->
    <!-- VIEW 3: BANK NODAL MICRO-HOLD PORTAL -->
    <!-- ============================================================== -->
    <div class="view-panel" id="view-bank">
        <div class="bank-grid">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <h2 style="font-size:16px; font-weight:700; color:#fff;">Bank Fraud Risk Management &amp; Micro-Hold Portal</h2>
                    <p style="font-size:12px; color:#94a3b8;">Participating Banks: SBI, HDFC, ICICI, Axis, PNB &bull; NPCI ISO 20022 Webhook Stream</p>
                </div>
                <div style="display:flex; gap:10px;">
                    <input type="text" placeholder="Search Zero-Knowledge Hash..." style="background:#0f172a; border:1px solid var(--panel-border); color:#fff; padding:6px 12px; border-radius:6px; font-size:12px; width:260px;" />
                    <button class="btn-act blue" style="padding:6px 12px;" onclick="alert('🔍 ZERO-KNOWLEDGE LOOKUP:\\n\\nHash: 0x8f2a... MATCHED in 3 Cybercrime FIRs (State of Haryana & Karnataka).')">
                        ZK Lookup
                    </button>
                </div>
            </div>

            <div class="table-container">
                <table class="data-table">
                    <thead>
                        <tr>
                            <th>Account Hash / Mask</th>
                            <th>Bank &amp; Branch</th>
                            <th>Velocity (kINR/m)</th>
                            <th>Layer Level</th>
                            <th>AI Flag Risk</th>
                            <th>Hold Status</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td>XXXXXX4819 (Hash: 0x7f1a)</td>
                            <td>State Bank of India &bull; Surat</td>
                            <td>142.8</td>
                            <td>Layer 1</td>
                            <td><span style="color:#ef4444; font-weight:700;">94.8% CRITICAL</span></td>
                            <td><span style="color:#38bdf8;">ACTIVE HOLD (28m)</span></td>
                            <td><button class="btn-act blue" style="padding:4px 8px; font-size:10px;" onclick="alert('Hold Extended by 30 mins')">Extend Hold</button></td>
                        </tr>
                        <tr>
                            <td>XXXXXX9921 (Hash: 0x3e4b)</td>
                            <td>HDFC Bank &bull; Taoru Nuh</td>
                            <td>98.4</td>
                            <td>Layer 2</td>
                            <td><span style="color:#ef4444; font-weight:700;">89.4% HIGH</span></td>
                            <td><span style="color:#10b981;">LOCKED</span></td>
                            <td><button class="btn-act blue" style="padding:4px 8px; font-size:10px;" onclick="alert('Account Frozen Permanently')">Permanent Freeze</button></td>
                        </tr>
                        <tr>
                            <td>XXXXXX1204 (Hash: 0x9a8c)</td>
                            <td>Axis Bank &bull; Indiranagar</td>
                            <td>45.2</td>
                            <td>Layer 1</td>
                            <td><span style="color:#f59e0b; font-weight:700;">64.2% MED</span></td>
                            <td><span style="color:#f59e0b;">MONITORING</span></td>
                            <td><button class="btn-act red" style="padding:4px 8px; font-size:10px;" onclick="alert('Micro-Hold Initiated!')">Trigger Micro-Hold</button></td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>

    <!-- ============================================================== -->
    <!-- VIEW 4: BLOCKCHAIN EVIDENCE LEDGER -->
    <!-- ============================================================== -->
    <div class="view-panel" id="view-blockchain">
        <div class="chain-container">
            <div>
                <h2 style="font-size:16px; font-weight:700; color:#fff;">Section 63 Bharatiya Sakshya Adhiniyam (BSA) Blockchain Evidence Ledger</h2>
                <p style="font-size:12px; color:#94a3b8;">Polygon Amoy Testnet &bull; Smart Contract: <code>0x9F4C...28A1</code> &bull; Immutable SHA-256 Case Dossiers</p>
            </div>

            <div class="block-card">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="font-weight:700; color:#a855f7;">BLOCK #492810 &bull; TX: 0x8a7f9b2c4e1d...</span>
                    <span style="font-size:11px; color:#10b981; font-family:'JetBrains Mono';">MINED 42 SECONDS AGO</span>
                </div>
                <div style="font-size:11px; color:#cbd5e1; font-family:'JetBrains Mono'; word-break:break-all;">
                    Evidence SHA-256: <code>e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855</code>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:11px; color:#94a3b8; margin-top:4px;">
                    <span>Complaint ID: <strong>NCRP-2026-884920</strong></span>
                    <span>Predicted Target: <strong>Taoru SBI ATM (Confidence: 89.4%)</strong></span>
                    <span>Officer: <strong>DSP Cyber Cell Gurugram</strong></span>
                </div>
            </div>

            <div class="block-card">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="font-weight:700; color:#a855f7;">BLOCK #492808 &bull; TX: 0x3d4e5f6a7b8c...</span>
                    <span style="font-size:11px; color:#10b981; font-family:'JetBrains Mono';">MINED 3 MINS AGO</span>
                </div>
                <div style="font-size:11px; color:#cbd5e1; font-family:'JetBrains Mono'; word-break:break-all;">
                    Evidence SHA-256: <code>8f4b2a9e1c3d5e7f0a2b4c6e8a0b2d4f6a8b0c2e4f6a8b0c2e4f6a8b0c2e4f6a</code>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:11px; color:#94a3b8; margin-top:4px;">
                    <span>Complaint ID: <strong>NCRP-2026-884891</strong></span>
                    <span>Predicted Target: <strong>Nuh Bypass HDFC (Confidence: 64.2%)</strong></span>
                    <span>Officer: <strong>Inspector Cyber Cell Bengaluru</strong></span>
                </div>
            </div>
        </div>
    </div>

</div>

<script>
    lucide.createIcons();

    // LEAFLET MAP INITIALIZATION
    const map = L.map('leaflet-map').setView([28.35, 77.05], 11);
    L.tileLayer('https://{{s}}.basemaps.cartocdn.com/dark_all/{{z}}/{{x}}/{{y}}{{r}}.png', {{
        attribution: '&copy; OpenStreetMap &copy; CARTO',
        maxZoom: 18
    }}).addTo(map);

    // ATM DATA PIN RENDERING
    const atms = [
        {{ name: "Taoru SBI ATM (High Risk)", lat: 28.2568, lon: 76.9534, risk: 89.4, color: "#ef4444" }},
        {{ name: "Nuh Bypass HDFC (Med Risk)", lat: 28.1152, lon: 77.0124, risk: 64.2, color: "#f59e0b" }},
        {{ name: "Indiranagar Axis (Low Risk)", lat: 28.4595, lon: 77.0266, risk: 42.1, color: "#38bdf8" }},
        {{ name: "Sector 14 Gurugram PNB", lat: 28.4722, lon: 77.0450, risk: 25.0, color: "#10b981" }}
    ];

    atms.forEach(atm => {{
        const circle = L.circleMarker([atm.lat, atm.lon], {{
            radius: atm.risk > 70 ? 12 : 8,
            color: atm.color,
            fillColor: atm.color,
            fillOpacity: 0.8
        }}).addTo(map);
        circle.bindPopup(`<strong>${{atm.name}}</strong><br/>Interception Risk: ${{atm.risk}}%`);
    }});

    // POLICE PATROL MARKER
    const policeIcon = L.divIcon({{
        className: 'police-pin',
        html: '<div style="background:#0284c7; border:2px solid #38bdf8; border-radius:4px; padding:3px 6px; font-size:10px; font-weight:700; color:#fff; white-space:nowrap; box-shadow:0 0 10px #38bdf8;">🚔 PCR 14</div>'
    }});
    L.marker([28.2700, 76.9700], {{ icon: policeIcon }}).addTo(map);

    // VIEW SWITCHER FUNCTION
    function switchView(viewId, btn) {{
        document.querySelectorAll('.view-panel').forEach(p => p.classList.remove('active'));
        document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        document.getElementById(viewId).classList.add('active');
        btn.classList.add('active');
        if(viewId === 'view-warroom') {{
            setTimeout(() => {{ map.invalidateSize(); }}, 200);
        }}
    }}

    // INCIDENT LOADER
    function loadIncident(index) {{
        const items = document.querySelectorAll('.queue-item');
        items.forEach(i => i.classList.remove('active'));
        items[index].classList.add('active');
    }}

    // SIMULATOR FUNCTION
    function runLiveCyberSimulation() {{
        alert("🚨 STARTING LIVE SIMULATION:\\n\\n1. Ingesting ₹15 Lakh Digital Arrest Scam from Helpline 1930...\\n2. GNN analyzing 3-hop multi-bank layering...\\n3. Spatiotemporal AI predicting ATM in Taoru Market (89.4% Confidence)...\\n4. Sealing Section 63 BSA Evidence on Polygon Blockchain...\\n5. Pushing turn-by-turn navigation to Police PCR Van 14!");
        map.flyTo([28.2568, 76.9534], 14, {{ duration: 1.5 }});
    }}
</script>
</body>
</html>
"""
    with open("DURGAM_COMPLETE_FEATURE_SKELETON.html", "w", encoding="utf-8") as f:
        f.write(html_code)
    print("[+] Generated DURGAM_COMPLETE_FEATURE_SKELETON.html")

if __name__ == '__main__':
    create_complete_feature_skeleton()
