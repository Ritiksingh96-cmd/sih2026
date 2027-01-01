import json

with open('sih2026_all_problem_statements.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Filter out empty/student innovation duplicates or inspect all
detailed_ps = []
for ps in data:
    title = ps.get('Problem Statement Title', '').strip()
    desc = ps.get('Description', '').strip()
    ps_id = ps.get('Problem Statement ID', '').strip()
    org = ps.get('Organization', '').strip()
    dept = ps.get('Department', '').strip()
    theme = ps.get('Theme', '').strip()
    cat = ps.get('Category', '').strip()
    
    detailed_ps.append({
        'id': ps_id,
        'title': title,
        'org': org,
        'dept': dept,
        'theme': theme,
        'category': cat,
        'desc': desc,
        'desc_length': len(desc)
    })

# Print breakdown of organizations and their specific problem statements
org_dict = {}
for p in detailed_ps:
    org_dict.setdefault(p['org'], []).append(p)

print(f"Total Unique Organizations: {len(org_dict)}")
for org, items in sorted(org_dict.items(), key=lambda x: len(x[1]), reverse=True):
    print(f"\n=== Organization: {org} ({len(items)} statements) ===")
    for item in items[:5]:
        print(f"  [{item['id']}] ({item['category']}) [{item['theme']}] {item['title'][:90]}")
    if len(items) > 5:
        print(f"  ... and {len(items)-5} more")
