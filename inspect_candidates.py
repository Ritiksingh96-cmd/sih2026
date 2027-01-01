import json

with open('shortlisted_detailed.json', 'r', encoding='utf-8') as f:
    candidates = json.load(f)

for c in candidates:
    print("=" * 80)
    print(f"PS ID: {c.get('Problem Statement ID')}")
    print(f"TITLE: {c.get('Problem Statement Title')}")
    print(f"ORGANIZATION: {c.get('Organization')} | DEPT: {c.get('Department')}")
    print(f"THEME: {c.get('Theme')} | CATEGORY: {c.get('Category')}")
    print(f"DATASET LINK: {c.get('Dataset Link', 'None')}")
    print(f"YOUTUBE LINK: {c.get('Youtube Link', 'None')}")
    print(f"\nDESCRIPTION:\n{c.get('Description')}\n")
