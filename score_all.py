import json

with open('sih2026_all_problem_statements.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Let's inspect the top problem statements per category
categories = {
    "Cybersecurity & Law Enforcement (MHA / I4C / AICTE)": ["26184", "26188", "26189", "26106", "26104", "26182", "26183", "26190"],
    "Smart Governance, Finance & Public Accountability (MoSPI / MoPNG)": ["26102", "26100", "26056", "26099", "26103"],
    "Geospatial, Disaster Resilience & Drone/Vision (NDRF / BEL / Space)": ["26191", "26192", "26127", "26126", "26123"],
    "Supply Chain, Industry & Transportation (Railways / Steel / Coal)": ["26027", "26028", "26006", "26021", "26024"]
}

report = []
for cat_name, ids in categories.items():
    report.append(f"\n==================== {cat_name} ====================")
    for ps_id in ids:
        matching = [p for p in data if p.get('Problem Statement ID') == ps_id]
        if matching:
            p = matching[0]
            report.append(f"\n[PS ID {ps_id}] {p.get('Problem Statement Title')}")
            report.append(f"Org: {p.get('Organization')} | Category: {p.get('Category')} | Theme: {p.get('Theme')}")
            report.append(f"Desc snippet: {p.get('Description', '')[:350]}...\n")

with open('top_categories_breakdown.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(report))

print("Saved top_categories_breakdown.txt")
