import json

with open('sih2026_all_problem_statements.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"Total PS loaded: {len(data)}")

# Let's inspect each problem statement in detail
software_ps = [ps for ps in data if ps.get('Category') == 'Software']
hardware_ps = [ps for ps in data if ps.get('Category') == 'Hardware']

print(f"Software: {len(software_ps)}, Hardware: {len(hardware_ps)}")

# Let's list all Software PS with ID, Title, Organization, and Theme
with open('software_ps_summary.txt', 'w', encoding='utf-8') as out:
    for ps in software_ps:
        out.write(f"ID: {ps.get('Problem Statement ID')} | Theme: {ps.get('Theme')} | Org: {ps.get('Organization')}\n")
        out.write(f"Title: {ps.get('Problem Statement Title')}\n")
        out.write(f"Desc snippet: {ps.get('Description', '')[:300]}...\n")
        out.write("-" * 80 + "\n")

print("Saved software_ps_summary.txt")
