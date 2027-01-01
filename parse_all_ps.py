import re
import json
import csv
import html

with open('sih2026_raw.html', 'r', encoding='utf-8') as f:
    raw_content = f.read()

# Let's inspect the structure of each table
tables = re.findall(r'<table[^>]*>(.*?)</table>', raw_content, flags=re.DOTALL | re.IGNORECASE)
print(f"Total tables found: {len(tables)}")

problem_statements = []

for idx, t in enumerate(tables):
    rows = re.findall(r'<tr[^>]*>(.*?)</tr>', t, flags=re.DOTALL | re.IGNORECASE)
    ps_data = {}
    for r in rows:
        cells = re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r, flags=re.DOTALL | re.IGNORECASE)
        if len(cells) >= 2:
            key = re.sub(r'<[^>]+>', '', cells[0]).strip()
            # For value, preserve linebreaks or clean tags properly
            val_raw = cells[1]
            # check for links
            links = re.findall(r'href=[\'"]([^\'"]+)[\'"]', val_raw)
            val_clean = re.sub(r'<br\s*/?>', '\n', val_raw, flags=re.IGNORECASE)
            val_clean = re.sub(r'<[^>]+>', ' ', val_clean)
            val_clean = html.unescape(val_clean).strip()
            val_clean = re.sub(r'[ \t]+', ' ', val_clean)
            
            key_clean = html.unescape(key).strip()
            ps_data[key_clean] = val_clean
            if links:
                ps_data[key_clean + '_links'] = links
        elif len(cells) == 1:
            pass
            
    if ps_data:
        ps_data['table_index'] = idx
        problem_statements.append(ps_data)

print(f"Parsed {len(problem_statements)} problem statements.")

# Let's inspect unique keys across all problem statements
all_keys = set()
for ps in problem_statements:
    all_keys.update(ps.keys())

print("All found keys:", sorted(list(all_keys)))

# Let's write to JSON
with open('sih2026_all_problem_statements.json', 'w', encoding='utf-8') as f:
    json.dump(problem_statements, f, indent=2, ensure_ascii=False)

# Write to CSV
if problem_statements:
    fieldnames = sorted(list(all_keys))
    # Move key identifiers to the front
    priority = ['Problem Statement ID', 'Problem Statement Title', 'Organization', 'Department', 'Category', 'Theme']
    for p in reversed(priority):
        if p in fieldnames:
            fieldnames.remove(p)
            fieldnames.insert(0, p)
            
    with open('sih2026_all_problem_statements.csv', 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for ps in problem_statements:
            writer.writerow(ps)

print("Saved JSON and CSV successfully.")

# Print some stats
themes = {}
categories = {}
orgs = {}

for ps in problem_statements:
    theme = ps.get('Theme', 'Unspecified')
    cat = ps.get('Category', 'Unspecified')
    org = ps.get('Organization', ps.get('Ministry/Organization', 'Unspecified'))
    
    themes[theme] = themes.get(theme, 0) + 1
    categories[cat] = categories.get(cat, 0) + 1
    orgs[org] = orgs.get(org, 0) + 1

print("\nCategories:", categories)
print("\nTop Themes:", sorted(themes.items(), key=lambda x: x[1], reverse=True)[:10])
print("\nTotal Unique Orgs:", len(orgs))
