import re
import json
import csv
import html

with open('sih2026_raw.html', 'r', encoding='utf-8') as f:
    content = f.read()

print(f"Total HTML length: {len(content)}")

# Find all tables
tables = re.findall(r'<table[^>]*>(.*?)</table>', content, flags=re.DOTALL | re.IGNORECASE)
print(f"Total tables found: {len(tables)}")

for idx, t in enumerate(tables):
    rows = re.findall(r'<tr[^>]*>(.*?)</tr>', t, flags=re.DOTALL | re.IGNORECASE)
    print(f"\nTable {idx} has {len(rows)} rows")
    if rows:
        header_cells = re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', rows[0], flags=re.DOTALL | re.IGNORECASE)
        clean_headers = [re.sub(r'<[^>]+>', '', c).strip() for c in header_cells]
        print(f"Header: {clean_headers}")
        if len(rows) > 1:
            row_cells = re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', rows[1], flags=re.DOTALL | re.IGNORECASE)
            clean_row = [re.sub(r'<[^>]+>', ' ', c).strip() for c in row_cells]
            print(f"Row 1: {clean_row}")
