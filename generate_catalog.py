import json
import os

with open('sih2026_all_problem_statements.json', 'r', encoding='utf-8') as f:
    all_ps = json.load(f)

# Sort PS by ID
all_ps_sorted = sorted(all_ps, key=lambda x: x.get('Problem Statement ID', ''))

# Generate SIH_2026_ALL_PROBLEM_STATEMENTS.md
with open('SIH_2026_ALL_PROBLEM_STATEMENTS.md', 'w', encoding='utf-8') as f:
    f.write("# Smart India Hackathon (SIH) 2026 - Master Problem Statements Directory\n\n")
    f.write(f"**Total Problem Statements Captured:** {len(all_ps_sorted)}\n\n")
    f.write("> This document contains the complete, unabridged catalog of all official problem statements parsed and indexed from the SIH portal for SIH 2026.\n\n")
    f.write("---\n\n")
    f.write("## Quick Summary Table\n\n")
    f.write("| PS ID | Title | Ministry / Organization | Category | Theme |\n")
    f.write("| :--- | :--- | :--- | :--- | :--- |\n")
    
    for ps in all_ps_sorted:
        ps_id = ps.get('Problem Statement ID', 'N/A')
        title = ps.get('Problem Statement Title', 'N/A').replace('|', '-')
        org = ps.get('Organization', ps.get('Ministry/Organization', 'N/A')).replace('|', '-')
        cat = ps.get('Category', 'N/A')
        theme = ps.get('Theme', 'N/A').replace('|', '-')
        f.write(f"| [{ps_id}](#ps-{ps_id.lower()}) | {title[:60]}... | {org[:30]} | {cat} | {theme} |\n")
        
    f.write("\n---\n\n## Full Problem Statements Detailed Catalog\n\n")
    
    for ps in all_ps_sorted:
        ps_id = ps.get('Problem Statement ID', 'N/A')
        title = ps.get('Problem Statement Title', 'N/A')
        org = ps.get('Organization', ps.get('Ministry/Organization', 'N/A'))
        dept = ps.get('Department', 'N/A')
        cat = ps.get('Category', 'N/A')
        theme = ps.get('Theme', 'N/A')
        desc = ps.get('Description', 'No description provided.')
        dataset = ps.get('Dataset Link', 'None provided')
        youtube = ps.get('Youtube Link', 'None provided')
        
        f.write(f"### <a id='ps-{ps_id.lower()}'></a>PS ID: {ps_id} - {title}\n\n")
        f.write(f"- **Organization:** {org}\n")
        if dept and dept != 'N/A':
            f.write(f"- **Department:** {dept}\n")
        f.write(f"- **Category:** `{cat}`\n")
        f.write(f"- **Theme:** `{theme}`\n")
        if dataset and dataset.strip():
            f.write(f"- **Dataset Link:** {dataset}\n")
        if youtube and youtube.strip():
            f.write(f"- **Video/Reference:** {youtube}\n")
        f.write(f"\n**Description & Requirements:**\n\n{desc}\n\n")
        f.write("---\n\n")

print("Generated SIH_2026_ALL_PROBLEM_STATEMENTS.md successfully.")
