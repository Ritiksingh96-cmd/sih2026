import os
import subprocess
import pypdf
import html
import re
from generate_exact_15_page_pdf import build_15_page_document

def render_and_check(font_size, line_height, margin_mm, h1_margin, h2_margin, p_margin):
    md_file = build_15_page_document()
    with open(md_file, "r", encoding="utf-8") as f:
        md_text = f.read()
        
    lines = md_text.split('\n')
    html_lines = []
    in_code_block = False
    code_lang = ""
    code_buffer = []
    in_table = False
    table_buffer = []
    
    for line in lines:
        if line.strip().startswith('```'):
            if in_code_block:
                in_code_block = False
                escaped_code = html.escape('\n'.join(code_buffer))
                html_lines.append(f'<pre><code class="language-{code_lang}">{escaped_code}</code></pre>')
                code_buffer = []
            else:
                in_code_block = True
                code_lang = line.strip()[3:].strip()
                code_buffer = []
            continue
            
        if in_code_block:
            code_buffer.append(line)
            continue
            
        if '|' in line and not line.strip().startswith('```'):
            if not in_table:
                in_table = True
                table_buffer = []
            table_buffer.append(line)
            continue
        else:
            if in_table:
                in_table = False
                if len(table_buffer) >= 2:
                    t_html = ['<table>']
                    headers = [c.strip() for c in table_buffer[0].split('|')[1:-1]]
                    t_html.append('<thead><tr>' + ''.join(f'<th>{html.escape(h)}</th>' for h in headers) + '</tr></thead>')
                    t_html.append('<tbody>')
                    for row_line in table_buffer[2:]:
                        cols = [c.strip() for c in row_line.split('|')[1:-1]]
                        if any(cols):
                            t_html.append('<tr>' + ''.join(f'<td>{html.escape(c)}</td>' for c in cols) + '</tr>')
                    t_html.append('</tbody></table>')
                    html_lines.append('\n'.join(t_html))
                table_buffer = []

        if line.startswith('# '):
            html_lines.append(f'<h1>{html.escape(line[2:].strip())}</h1>')
        elif line.startswith('## '):
            html_lines.append(f'<h2>{html.escape(line[3:].strip())}</h2>')
        elif line.startswith('### '):
            html_lines.append(f'<h3>{html.escape(line[4:].strip())}</h3>')
        elif line.startswith('#### '):
            html_lines.append(f'<h4>{html.escape(line[5:].strip())}</h4>')
        elif line.strip() == '---':
            html_lines.append('<hr/>')
        elif line.startswith('> '):
            html_lines.append(f'<blockquote>{html.escape(line[2:].strip())}</blockquote>')
        elif line.strip().startswith('- ') or line.strip().startswith('* '):
            item_text = line.strip()[2:].strip()
            item_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html.escape(item_text))
            item_text = re.sub(r'`(.*?)`', r'<code>\1</code>', item_text)
            html_lines.append(f'<li>{item_text}</li>')
        elif line.strip():
            p_text = html.escape(line)
            p_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', p_text)
            p_text = re.sub(r'`(.*?)`', r'<code>\1</code>', p_text)
            html_lines.append(f'<p>{p_text}</p>')
            
    body_content = '\n'.join(html_lines)
    
    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Project Kavach-AI Master Technical Documentation (15 Pages)</title>
<style>
    @page {{
        size: A4 portrait;
        margin: {margin_mm}mm {margin_mm}mm {margin_mm}mm {margin_mm}mm;
        @bottom-right {{
            content: "Page " counter(page) " of 15";
            font-size: 8pt;
            font-weight: bold;
            color: #475569;
        }}
        @bottom-left {{
            content: "PROJECT KAVACH-AI | MHA & I4C - SIH 2026";
            font-size: 8pt;
            font-weight: bold;
            color: #475569;
        }}
    }}
    body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
        color: #0f172a;
        line-height: {line_height};
        font-size: {font_size}pt;
        background: #ffffff;
        margin: 0;
        padding: 0;
    }}
    h1 {{
        color: #0f172a;
        font-size: {font_size + 5}pt;
        border-bottom: 2px solid #2563eb;
        padding-bottom: 3px;
        margin-top: {h1_margin}px;
        margin-bottom: 4px;
    }}
    h2 {{
        color: #1e3a8a;
        font-size: {font_size + 2.5}pt;
        border-bottom: 1px solid #cbd5e1;
        padding-bottom: 2px;
        margin-top: {h2_margin}px;
        margin-bottom: 3px;
        page-break-after: avoid;
    }}
    h3 {{
        color: #1e40af;
        font-size: {font_size + 1}pt;
        margin-top: 6px;
        margin-bottom: 2px;
        page-break-after: avoid;
    }}
    h4 {{
        color: #2563eb;
        font-size: {font_size + 0.5}pt;
        margin-top: 4px;
        margin-bottom: 2px;
    }}
    p {{
        margin: {p_margin}px 0;
        text-align: justify;
    }}
    blockquote {{
        background: #f1f5f9;
        border-left: 3px solid #2563eb;
        padding: 4px 8px;
        margin: 5px 0;
        color: #334155;
        font-size: {font_size - 0.5}pt;
        border-radius: 0 4px 4px 0;
    }}
    table {{
        width: 100%;
        border-collapse: collapse;
        margin: 5px 0;
        font-size: {font_size - 1.2}pt;
        page-break-inside: avoid;
    }}
    th, td {{
        border: 1px solid #cbd5e1;
        padding: 3px 5px;
        text-align: left;
    }}
    th {{
        background: #1e293b;
        color: #ffffff;
        font-weight: 600;
    }}
    tr:nth-child(even) {{
        background: #f8fafc;
    }}
    pre {{
        background: #0f172a;
        color: #f8fafc;
        padding: 5px 8px;
        border-radius: 4px;
        font-family: "Consolas", "Courier New", monospace;
        font-size: {font_size - 1.4}pt;
        margin: 5px 0;
        line-height: 1.2;
        page-break-inside: avoid;
    }}
    code {{
        background: #e2e8f0;
        color: #0f172a;
        padding: 1px 3px;
        border-radius: 3px;
        font-family: "Consolas", "Courier New", monospace;
        font-size: {font_size - 1.0}pt;
    }}
    pre code {{
        background: none;
        color: #38bdf8;
        padding: 0;
    }}
    hr {{
        border: 0;
        height: 1px;
        background: #cbd5e1;
        margin: 6px 0;
    }}
    li {{
        margin: 1.5px 0;
    }}
    ul, ol {{
        margin: 2px 0;
        padding-left: 16px;
    }}
</style>
</head>
<body>
{body_content}
</body>
</html>
"""
    
    html_file = "KAVACH_AI_MASTER_15_PAGE_REPORT.html"
    pdf_file = "KAVACH_AI_MASTER_15_PAGE_REPORT.pdf"
    
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_doc)
        
    browser = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
    if not os.path.exists(browser):
        browser = r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'
        
    cmd = [
        browser,
        '--headless',
        '--disable-gpu',
        '--no-pdf-header-footer',
        f'--print-to-pdf={os.path.abspath(pdf_file)}',
        os.path.abspath(html_file)
    ]
    
    subprocess.run(cmd, capture_output=True, text=True)
    
    reader = pypdf.PdfReader(pdf_file)
    return len(reader.pages)

# Calibration search
trials = [
    # (font_size, line_height, margin_mm, h1_margin, h2_margin, p_margin)
    (8.2, 1.28, 10, 8, 6, 1.8),
    (8.4, 1.30, 11, 9, 7, 2.0),
    (8.6, 1.32, 12, 10, 8, 2.2),
    (8.8, 1.34, 12, 10, 8, 2.2),
    (9.0, 1.36, 13, 11, 9, 2.5),
    (9.2, 1.38, 14, 12, 10, 2.8),
    (9.4, 1.40, 14, 12, 10, 3.0),
]

for t in trials:
    pages = render_and_check(*t)
    print(f"Trial {t} -> Result: {pages} pages")
    if pages == 15:
        print(f"\n[***] FOUND EXACT 15 PAGES MATCH! Params: {t}")
        break
