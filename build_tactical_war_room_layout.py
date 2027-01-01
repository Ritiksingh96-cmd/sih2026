import os

def create_war_room_layout():
    html_code = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>PROJECT DURGAM — National Cybercrime Tactical Command War Room</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&family=Orbitron:wght@600;800&display=swap" rel="stylesheet">
<!-- Lucide Icons -->
<script src="https://unpkg.com/lucide@latest"></script>
<style>
    :root {
        --bg-canvas: #060911;
        --panel-bg: rgba(13, 19, 33, 0.85);
        --panel-border: rgba(51, 65, 85, 0.6);
        --accent-cyan: #38bdf8;
        --accent-blue: #0284c7;
        --threat-red: #ef4444;
        --warning-amber: #f59e0b;
        --tactical-green: #10b981;
        --text-primary: #f8fafc;
        --text-secondary: #94a3b8;
        --text-muted: #64748b;
    }
    * {
        box-sizing: border-box;
        margin: 0;
        padding: 0;
        user-select: none;
    }
    body {
        font-family: 'Inter', -apple-system, sans-serif;
        background-color: var(--bg-canvas);
        color: var(--text-primary);
        height: 100vh;
        overflow: hidden;
        display: flex;
        flex-direction: column;
    }

    /* TOP COMMAND BAR */
    header.command-bar {
        height: 60px;
        background: rgba(10, 15, 29, 0.95);
        border-bottom: 1px solid var(--panel-border);
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 24px;
        backdrop-filter: blur(12px);
        z-index: 100;
    }
    .brand-group {
        display: flex;
        align-items: center;
        gap: 14px;
    }
    .logo-shield {
        width: 36px;
        height: 36px;
        background: linear-gradient(135deg, #0284c7 0%, #1e3a8a 100%);
        border: 1px solid var(--accent-cyan);
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 0 15px rgba(56, 189, 248, 0.3);
    }
    .brand-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 18px;
        font-weight: 800;
        letter-spacing: 1.5px;
        background: linear-gradient(135deg, #ffffff 0%, #38bdf8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .brand-subtitle {
        font-size: 11px;
        color: var(--text-secondary);
        letter-spacing: 0.5px;
    }
    .status-badges {
        display: flex;
        align-items: center;
        gap: 12px;
    }
    .badge {
        display: flex;
        align-items: center;
        gap: 6px;
        padding: 4px 10px;
        border-radius: 6px;
        font-size: 11px;
        font-family: 'JetBrains Mono', monospace;
        font-weight: 600;
        background: rgba(15, 23, 42, 0.8);
        border: 1px solid var(--panel-border);
    }
    .badge.live {
        color: var(--tactical-green);
        border-color: rgba(16, 185, 129, 0.4);
    }
    .dot-pulse {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background-color: var(--tactical-green);
        box-shadow: 0 0 8px var(--tactical-green);
        animation: pulse 1.5s infinite;
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.4; transform: scale(0.8); }
    }
    .btn-inject {
        background: linear-gradient(135deg, #dc2626 0%, #991b1b 100%);
        color: #fff;
        border: 1px solid rgba(239, 68, 68, 0.5);
        padding: 8px 16px;
        border-radius: 8px;
        font-size: 12px;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
        cursor: pointer;
        display: flex;
        align-items: center;
        gap: 8px;
        box-shadow: 0 0 15px rgba(239, 68, 68, 0.4);
        transition: all 0.2s;
    }
    .btn-inject:hover {
        transform: translateY(-1px);
        box-shadow: 0 0 20px rgba(239, 68, 68, 0.7);
    }

    /* MAIN WAR ROOM GRID */
    main.war-room-grid {
        flex: 1;
        display: grid;
        grid-template-columns: 340px 1fr 380px;
        gap: 12px;
        padding: 12px;
        overflow: hidden;
    }

    /* CARDS & PANELS */
    .panel {
        background: var(--panel-bg);
        border: 1px solid var(--panel-border);
        border-radius: 12px;
        display: flex;
        flex-direction: column;
        backdrop-filter: blur(16px);
        overflow: hidden;
    }
    .panel-header {
        padding: 14px 16px;
        border-bottom: 1px solid var(--panel-border);
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: rgba(15, 23, 42, 0.6);
    }
    .panel-title {
        font-size: 13px;
        font-weight: 700;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        display: flex;
        align-items: center;
        gap: 8px;
        color: var(--accent-cyan);
    }
    .panel-count {
        font-family: 'JetBrains Mono', monospace;
        font-size: 11px;
        background: rgba(56, 189, 248, 0.15);
        color: var(--accent-cyan);
        padding: 2px 6px;
        border-radius: 4px;
    }

    /* LEFT QUEUE */
    .incident-list {
        flex: 1;
        overflow-y: auto;
        padding: 8px;
        display: flex;
        flex-direction: column;
        gap: 8px;
    }
    .incident-card {
        background: rgba(15, 23, 42, 0.6);
        border: 1px solid var(--panel-border);
        border-radius: 8px;
        padding: 12px;
        cursor: pointer;
        transition: all 0.2s;
        position: relative;
    }
    .incident-card.active, .incident-card:hover {
        background: rgba(30, 41, 59, 0.8);
        border-color: var(--accent-cyan);
        box-shadow: 0 0 12px rgba(56, 189, 248, 0.2);
    }
    .incident-card.critical {
        border-left: 4px solid var(--threat-red);
    }
    .incident-card.warning {
        border-left: 4px solid var(--warning-amber);
    }
    .card-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 6px;
    }
    .card-id {
        font-family: 'JetBrains Mono', monospace;
        font-size: 12px;
        font-weight: 700;
        color: #fff;
    }
    .countdown-pill {
        font-family: 'JetBrains Mono', monospace;
        font-size: 11px;
        font-weight: 700;
        padding: 2px 6px;
        border-radius: 4px;
        background: rgba(239, 68, 68, 0.2);
        color: var(--threat-red);
        border: 1px solid rgba(239, 68, 68, 0.3);
        display: flex;
        align-items: center;
        gap: 4px;
    }
    .card-crime {
        font-size: 12px;
        color: var(--text-secondary);
        margin-bottom: 6px;
    }
    .card-meta {
        display: flex;
        justify-content: space-between;
        font-size: 11px;
        color: var(--text-muted);
    }
    .card-meta strong {
        color: #fff;
        font-family: 'JetBrains Mono', monospace;
    }

    /* CENTER MAP CANVAS */
    .map-container {
        position: relative;
        flex: 1;
        background: #090e1a;
        overflow: hidden;
    }
    .map-canvas {
        width: 100%;
        height: 100%;
        background-image: 
            radial-gradient(rgba(56, 189, 248, 0.08) 1px, transparent 1px),
            linear-gradient(to right, rgba(15, 23, 42, 0.5) 1px, transparent 1px),
            linear-gradient(to bottom, rgba(15, 23, 42, 0.5) 1px, transparent 1px);
        background-size: 24px 24px, 48px 48px, 48px 48px;
        position: relative;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .map-overlay-controls {
        position: absolute;
        top: 16px;
        left: 16px;
        display: flex;
        gap: 8px;
        z-index: 10;
    }
    .map-btn {
        background: rgba(15, 23, 42, 0.85);
        border: 1px solid var(--panel-border);
        color: var(--text-secondary);
        padding: 6px 12px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 600;
        cursor: pointer;
        display: flex;
        align-items: center;
        gap: 6px;
        backdrop-filter: blur(8px);
    }
    .map-btn.active {
        color: var(--accent-cyan);
        border-color: var(--accent-cyan);
        background: rgba(56, 189, 248, 0.15);
    }

    /* ATM RADAR NODES ON MAP */
    .atm-marker {
        position: absolute;
        display: flex;
        flex-direction: column;
        align-items: center;
        cursor: pointer;
        transform: translate(-50%, -50%);
        transition: all 0.3s;
    }
    .atm-pin {
        width: 32px;
        height: 32px;
        background: rgba(220, 38, 38, 0.9);
        border: 2px solid #ff4444;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #fff;
        box-shadow: 0 0 20px rgba(239, 68, 68, 0.8);
        position: relative;
        z-index: 2;
    }
    .radar-ring {
        position: absolute;
        width: 90px;
        height: 90px;
        border-radius: 50%;
        border: 1.5px solid rgba(239, 68, 68, 0.6);
        background: rgba(239, 68, 68, 0.1);
        animation: radar-expand 2s infinite ease-out;
        z-index: 1;
    }
    @keyframes radar-expand {
        0% { transform: scale(0.3); opacity: 1; }
        100% { transform: scale(1.6); opacity: 0; }
    }
    .atm-label {
        margin-top: 6px;
        background: rgba(10, 15, 29, 0.9);
        border: 1px solid var(--threat-red);
        color: #fff;
        padding: 4px 8px;
        border-radius: 4px;
        font-size: 11px;
        font-family: 'JetBrains Mono', monospace;
        font-weight: 700;
        white-space: nowrap;
        box-shadow: 0 4px 6px rgba(0,0,0,0.4);
    }

    /* POLICE PATROL MARKER */
    .pcr-marker {
        position: absolute;
        transform: translate(-50%, -50%);
        display: flex;
        flex-direction: column;
        align-items: center;
    }
    .pcr-pin {
        width: 28px;
        height: 28px;
        background: #0284c7;
        border: 2px solid var(--accent-cyan);
        border-radius: 6px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #fff;
        box-shadow: 0 0 15px rgba(56, 189, 248, 0.6);
    }
    .pcr-label {
        margin-top: 4px;
        background: rgba(10, 15, 29, 0.9);
        border: 1px solid var(--accent-cyan);
        color: var(--accent-cyan);
        padding: 2px 6px;
        border-radius: 4px;
        font-size: 10px;
        font-family: 'JetBrains Mono', monospace;
        font-weight: 600;
    }

    /* RIGHT DETAIL & GRAPH PANEL */
    .detail-content {
        flex: 1;
        overflow-y: auto;
        padding: 16px;
        display: flex;
        flex-direction: column;
        gap: 16px;
    }
    .graph-preview-box {
        height: 180px;
        background: rgba(10, 15, 29, 0.8);
        border: 1px solid var(--panel-border);
        border-radius: 8px;
        position: relative;
        overflow: hidden;
        display: flex;
        align-items: center;
        justify-content: space-around;
        padding: 10px;
    }
    .graph-node {
        display: flex;
        flex-direction: column;
        align-items: center;
        z-index: 2;
    }
    .node-circle {
        width: 32px;
        height: 32px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 10px;
        font-weight: 700;
        border: 2px solid;
    }
    .node-victim { background: rgba(56, 189, 248, 0.2); border-color: var(--accent-cyan); color: var(--accent-cyan); }
    .node-mule1 { background: rgba(245, 158, 11, 0.2); border-color: var(--warning-amber); color: var(--warning-amber); }
    .node-mule2 { background: rgba(245, 158, 11, 0.2); border-color: var(--warning-amber); color: var(--warning-amber); }
    .node-atm { background: rgba(239, 68, 68, 0.2); border-color: var(--threat-red); color: var(--threat-red); }
    .node-text { font-size: 10px; margin-top: 4px; color: var(--text-secondary); font-family: 'JetBrains Mono', monospace; }
    
    .graph-line {
        position: absolute;
        height: 2px;
        background: linear-gradient(90deg, var(--accent-cyan) 0%, var(--warning-amber) 50%, var(--threat-red) 100%);
        top: 50%;
        left: 40px;
        right: 40px;
        z-index: 1;
    }

    /* ACTION BUTTONS */
    .action-grid {
        display: flex;
        flex-direction: column;
        gap: 10px;
    }
    .btn-action {
        padding: 12px;
        border-radius: 8px;
        font-size: 12px;
        font-weight: 700;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 8px;
        transition: all 0.2s;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .btn-dispatch {
        background: #dc2626;
        color: #fff;
        border: 1px solid rgba(239, 68, 68, 0.6);
        box-shadow: 0 0 15px rgba(220, 38, 38, 0.4);
    }
    .btn-dispatch:hover { background: #ef4444; }
    
    .btn-hold {
        background: rgba(2, 132, 199, 0.2);
        color: var(--accent-cyan);
        border: 1px solid var(--accent-blue);
    }
    .btn-hold:hover { background: rgba(2, 132, 199, 0.4); }

    .btn-blockchain {
        background: rgba(67, 56, 202, 0.2);
        color: #a5b4fc;
        border: 1px solid #6366f1;
        font-family: 'JetBrains Mono', monospace;
    }
    .btn-blockchain:hover { background: rgba(67, 56, 202, 0.4); }

    /* STAT CARD MINI */
    .stat-mini-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 8px;
    }
    .stat-mini-card {
        background: rgba(10, 15, 29, 0.6);
        border: 1px solid var(--panel-border);
        border-radius: 6px;
        padding: 8px 10px;
    }
    .stat-label { font-size: 10px; color: var(--text-muted); }
    .stat-value { font-size: 13px; font-weight: 700; font-family: 'JetBrains Mono', monospace; color: #fff; margin-top: 2px; }
</style>
</head>
<body>

<!-- TOP COMMAND BAR -->
<header class="command-bar">
    <div class="brand-group">
        <div class="logo-shield">
            <i data-lucide="shield-alert" style="color: #38bdf8; width: 20px; height: 20px;"></i>
        </div>
        <div>
            <div class="brand-title">PROJECT DURGAM</div>
            <div class="brand-subtitle">MHA / I4C &bull; SIH 2026 PS ID: 26184 &bull; TACTICAL WAR ROOM</div>
        </div>
    </div>

    <div class="status-badges">
        <div class="badge live">
            <div class="dot-pulse"></div>
            <span>WEBSOCKET LIVE</span>
        </div>
        <div class="badge" style="color: #38bdf8;">
            <i data-lucide="lock" style="width: 12px; height: 12px;"></i>
            <span>AIR-GAPPED NIC GRID</span>
        </div>
        <div class="badge" style="color: #a5b4fc;">
            <i data-lucide="link" style="width: 12px; height: 12px;"></i>
            <span>POLYGON AMOY #492810</span>
        </div>
        <button class="btn-inject" onclick="simulateNewIncident()">
            <i data-lucide="zap" style="width: 14px; height: 14px;"></i>
            <span>⚡ INJECT 1930 LIVE INCIDENT</span>
        </button>
    </div>
</header>

<!-- MAIN WAR ROOM GRID -->
<main class="war-room-grid">
    <!-- LEFT PANEL: INCIDENT QUEUE -->
    <section class="panel">
        <div class="panel-header">
            <div class="panel-title">
                <i data-lucide="activity" style="width: 16px; height: 16px;"></i>
                <span>Active Golden Hour Queue</span>
            </div>
            <span class="panel-count" id="queue-count">3 ACTIVE</span>
        </div>
        <div class="incident-list" id="incident-container">
            <!-- INCIDENT 1 -->
            <div class="incident-card critical active" onclick="selectIncident(this, 'Taoru SBI ATM', 89.4, '₹15,00,000', '18m 42s', 'NCRP-2026-884920')">
                <div class="card-top">
                    <span class="card-id">NCRP-2026-884920</span>
                    <span class="countdown-pill"><i data-lucide="clock" style="width: 10px; height: 10px;"></i> 18m 42s</span>
                </div>
                <div class="card-crime">Digital Arrest &bull; Senior Citizen Extortion</div>
                <div class="card-meta">
                    <span>Loss: <strong>₹15,00,000</strong></span>
                    <span>Target: <strong style="color:#ef4444;">Taoru SBI ATM (89.4%)</strong></span>
                </div>
            </div>

            <!-- INCIDENT 2 -->
            <div class="incident-card warning" onclick="selectIncident(this, 'Nuh Bypass HDFC', 64.2, '₹4,50,000', '31m 10s', 'NCRP-2026-884891')">
                <div class="card-top">
                    <span class="card-id">NCRP-2026-884891</span>
                    <span class="countdown-pill" style="color: var(--warning-amber); border-color: rgba(245, 158, 11, 0.4); background: rgba(245, 158, 11, 0.1);">
                        <i data-lucide="clock" style="width: 10px; height: 10px;"></i> 31m 10s
                    </span>
                </div>
                <div class="card-crime">Telegram VIP Task &bull; Merchant QR Fraud</div>
                <div class="card-meta">
                    <span>Loss: <strong>₹4,50,000</strong></span>
                    <span>Target: <strong style="color:#f59e0b;">Nuh Bypass HDFC (64.2%)</strong></span>
                </div>
            </div>

            <!-- INCIDENT 3 -->
            <div class="incident-card" onclick="selectIncident(this, 'Indiranagar Axis', 42.1, '₹2,80,000', '44m 05s', 'NCRP-2026-884812')">
                <div class="card-top">
                    <span class="card-id">NCRP-2026-884812</span>
                    <span class="countdown-pill" style="color: #38bdf8; border-color: rgba(56, 189, 248, 0.4); background: rgba(56, 189, 248, 0.1);">
                        <i data-lucide="clock" style="width: 10px; height: 10px;"></i> 44m 05s
                    </span>
                </div>
                <div class="card-crime">Chinese Loan App &bull; Extortion Ring</div>
                <div class="card-meta">
                    <span>Loss: <strong>₹2,80,000</strong></span>
                    <span>Target: <strong>Indiranagar Axis (42.1%)</strong></span>
                </div>
            </div>
        </div>
    </section>

    <!-- CENTER PANEL: 3D MAP CANVAS -->
    <section class="panel map-container">
        <div class="map-overlay-controls">
            <button class="map-btn active"><i data-lucide="layers" style="width: 12px; height: 12px;"></i> ST-KDE Heatmap</button>
            <button class="map-btn active"><i data-lucide="radio" style="width: 12px; height: 12px;"></i> PCR Van Telemetry</button>
            <button class="map-btn"><i data-lucide="navigation" style="width: 12px; height: 12px;"></i> 5-Min Isochrone</button>
        </div>

        <div class="map-canvas" id="map-canvas">
            <!-- TARGET ATM PIN 1 (HIGH RISK) -->
            <div class="atm-marker" style="top: 45%; left: 52%;" id="target-atm-marker">
                <div class="radar-ring"></div>
                <div class="atm-pin">
                    <i data-lucide="map-pin" style="width: 16px; height: 16px;"></i>
                </div>
                <div class="atm-label" id="target-atm-name">Taoru SBI ATM (Risk: 89.4%)</div>
            </div>

            <!-- CANDIDATE ATM PIN 2 -->
            <div class="atm-marker" style="top: 30%; left: 70%; opacity: 0.7;">
                <div class="atm-pin" style="background: #d97706; border-color: #fbbf24; width: 26px; height: 26px;">
                    <i data-lucide="map-pin" style="width: 14px; height: 14px;"></i>
                </div>
                <div class="atm-label" style="border-color: #f59e0b;">Nuh Bypass HDFC (64.2%)</div>
            </div>

            <!-- POLICE PATROL UNIT PCR 14 -->
            <div class="pcr-marker" style="top: 60%; left: 40%;">
                <div class="pcr-pin">
                    <i data-lucide="car" style="width: 16px; height: 16px;"></i>
                </div>
                <div class="pcr-label">🚔 PCR Van 14 (1.2 km away)</div>
            </div>
        </div>
    </section>

    <!-- RIGHT PANEL: GNN GRAPH & INTERCEPTION CONTROL -->
    <section class="panel">
        <div class="panel-header">
            <div class="panel-title">
                <i data-lucide="git-merge" style="width: 16px; height: 16px;"></i>
                <span>GNN Money Trail &amp; Actions</span>
            </div>
            <span class="panel-count" style="color: var(--threat-red); background: rgba(239, 68, 68, 0.15);">CRITICAL</span>
        </div>

        <div class="detail-content">
            <!-- GNN MONEY LAUNDERING GRAPH MINI -->
            <div class="graph-preview-box">
                <div class="graph-line"></div>
                <div class="graph-node">
                    <div class="node-circle node-victim">V</div>
                    <div class="node-text">Victim</div>
                </div>
                <div class="graph-node">
                    <div class="node-circle node-mule1">M1</div>
                    <div class="node-text">Axis Surat</div>
                </div>
                <div class="graph-node">
                    <div class="node-circle node-mule2">M2</div>
                    <div class="node-text">HDFC Taoru</div>
                </div>
                <div class="graph-node">
                    <div class="node-circle node-atm">ATM</div>
                    <div class="node-text">Taoru SBI</div>
                </div>
            </div>

            <!-- METRIC CARDS -->
            <div class="stat-mini-grid">
                <div class="stat-mini-card">
                    <div class="stat-label">STOLEN AMOUNT</div>
                    <div class="stat-value" id="disp-amount">₹15,00,000</div>
                </div>
                <div class="stat-mini-card">
                    <div class="stat-label">LAYER VELOCITY (V_mule)</div>
                    <div class="stat-value" style="color: var(--threat-red);">142.8 kINR/min</div>
                </div>
                <div class="stat-mini-card">
                    <div class="stat-label">PREDICTED CASH-OUT</div>
                    <div class="stat-value" style="color: var(--accent-cyan);" id="disp-leadtime">In ~22 Mins</div>
                </div>
                <div class="stat-mini-card">
                    <div class="stat-label">ESTIMATED RECOVERY</div>
                    <div class="stat-value" style="color: var(--tactical-green);">94.2% (Pre-Hold)</div>
                </div>
            </div>

            <!-- BLOCKCHAIN CERTIFICATE CARD -->
            <div style="background: rgba(67, 56, 202, 0.1); border: 1px solid rgba(99, 102, 241, 0.3); border-radius: 8px; padding: 10px;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                    <span style="font-size: 11px; font-weight: 700; color: #a5b4fc; display: flex; align-items: center; gap: 4px;">
                        <i data-lucide="file-check" style="width: 12px; height: 12px;"></i> BSA Sec 63 Blockchain Sealed
                    </span>
                    <span style="font-size: 10px; font-family: 'JetBrains Mono'; color: #818cf8;">Polygon #492810</span>
                </div>
                <div style="font-size: 10px; font-family: 'JetBrains Mono'; color: var(--text-muted); word-break: break-all;">
                    0x7f9a8b1c4e2d3f5a6b7c8d9e0f1a2b3c4d5e6f7a...
                </div>
            </div>

            <!-- TACTICAL ACTIONS -->
            <div class="action-grid">
                <button class="btn-action btn-dispatch" onclick="triggerDispatch()">
                    <i data-lucide="radio" style="width: 16px; height: 16px;"></i>
                    <span>🚨 Dispatch PCR Van 14 (1.2 km)</span>
                </button>
                <button class="btn-action btn-hold" onclick="triggerMicroHold()">
                    <i data-lucide="lock" style="width: 16px; height: 16px;"></i>
                    <span>❄️ Trigger 30-Min Bank Hold (NPCI)</span>
                </button>
                <button class="btn-action btn-blockchain" onclick="exportDossier()">
                    <i data-lucide="download" style="width: 16px; height: 16px;"></i>
                    <span>📜 Export Section 63 BSA Dossier</span>
                </button>
            </div>
        </div>
    </section>
</main>

<script>
    lucide.createIcons();

    function selectIncident(element, atmName, risk, amount, time, id) {
        document.querySelectorAll('.incident-card').forEach(c => c.classList.remove('active'));
        element.classList.add('active');
        document.getElementById('target-atm-name').innerText = `${atmName} (Risk: ${risk}%)`;
        document.getElementById('disp-amount').innerText = amount;
    }

    function triggerDispatch() {
        alert("🚔 TACTICAL DISPATCH BROADCASTED!\\n\\nTurn-by-turn police navigation pushed to Haryana PCR Van 14.\\nTarget: Taoru SBI ATM (ETA: 3 mins 40 sec).");
    }

    function triggerMicroHold() {
        alert("❄️ NPCI SUB-SECOND MICRO-HOLD ACTIVE!\\n\\n30-Minute freeze initiated across beneficiary debit cards. Cash dispense blocked at ATM switch.");
    }

    function exportDossier() {
        alert("📜 COURT-ADMISSIBLE FORENSIC DOSSIER GENERATED!\\n\\nSection 63 Bharatiya Sakshya Adhiniyam Certificate cryptographically verified on Polygon Blockchain.");
    }

    function simulateNewIncident() {
        const container = document.getElementById('incident-container');
        const newCard = document.createElement('div');
        newCard.className = 'incident-card critical';
        newCard.onclick = function() { selectIncident(this, 'Sector 14 Gurugram ATM', 91.8, '₹8,50,000', '14m 20s', 'NCRP-2026-884999'); };
        newCard.innerHTML = `
            <div class="card-top">
                <span class="card-id">NCRP-2026-884999 [NEW]</span>
                <span class="countdown-pill"><i data-lucide="clock" style="width: 10px; height: 10px;"></i> 14m 20s</span>
            </div>
            <div class="card-crime">Digital Arrest &bull; Fake Police Impersonation</div>
            <div class="card-meta">
                <span>Loss: <strong>₹8,50,000</strong></span>
                <span>Target: <strong style="color:#ef4444;">Sector 14 Gurugram (91.8%)</strong></span>
            </div>
        `;
        container.prepend(newCard);
        lucide.createIcons();
        document.getElementById('queue-count').innerText = '4 ACTIVE';
        selectIncident(newCard, 'Sector 14 Gurugram ATM', 91.8, '₹8,50,000', '14m 20s', 'NCRP-2026-884999');
        alert("⚡ 1930 LIVE INCIDENT INGESTED!\\n\\n• Complaint ID: NCRP-2026-884999\\n• Debited Amount: ₹8,50,000\\n• Multi-Hop GNN Extracted: 3 Hops\\n• Predicted Target: Sector 14 Gurugram ATM (91.8% Risk)");
    }
</script>
</body>
</html>
"""
    with open("DURGAM_TACTICAL_WAR_ROOM_LAYOUT.html", "w", encoding="utf-8") as f:
        f.write(html_code)
    print("[+] Generated DURGAM_TACTICAL_WAR_ROOM_LAYOUT.html")

if __name__ == '__main__':
    create_war_room_layout()
