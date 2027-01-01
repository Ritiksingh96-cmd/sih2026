import subprocess
import os
import re
import html

def markdown_to_html(md_text, title="Kavach-AI Documentation"):
    # Convert basic markdown elements to HTML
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
            
        # Table handling
        if '|' in line and not line.strip().startswith('```'):
            if not in_table:
                in_table = True
                table_buffer = []
            table_buffer.append(line)
            continue
        else:
            if in_table:
                in_table = False
                # Parse table
                if len(table_buffer) >= 2:
                    t_html = ['<table>']
                    # Header
                    headers = [c.strip() for c in table_buffer[0].split('|')[1:-1]]
                    t_html.append('<thead><tr>' + ''.join(f'<th>{html.escape(h)}</th>' for h in headers) + '</tr></thead>')
                    t_html.append('<tbody>')
                    # Rows
                    for row_line in table_buffer[2:]:
                        cols = [c.strip() for c in row_line.split('|')[1:-1]]
                        if any(cols):
                            t_html.append('<tr>' + ''.join(f'<td>{html.escape(c)}</td>' for c in cols) + '</tr>')
                    t_html.append('</tbody></table>')
                    html_lines.append('\n'.join(t_html))
                table_buffer = []

        # Headings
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
            # bold formatting in list
            item_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html.escape(item_text))
            item_text = re.sub(r'`(.*?)`', r'<code>\1</code>', item_text)
            html_lines.append(f'<li>{item_text}</li>')
        elif line.strip():
            p_text = html.escape(line)
            p_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', p_text)
            p_text = re.sub(r'`(.*?)`', r'<code>\1</code>', p_text)
            html_lines.append(f'<p>{p_text}</p>')
        else:
            html_lines.append('<br/>')
            
    body_content = '\n'.join(html_lines)
    
    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{title}</title>
<style>
    @page {{
        size: A4;
        margin: 20mm 15mm 20mm 15mm;
        @bottom-right {{
            content: counter(page);
        }}
    }}
    body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        color: #1a202c;
        line-height: 1.6;
        font-size: 11pt;
        background: #ffffff;
        padding: 10px;
    }}
    h1 {{
        color: #0f172a;
        font-size: 20pt;
        border-bottom: 2px solid #2563eb;
        padding-bottom: 8px;
        margin-top: 24px;
        page-break-before: auto;
    }}
    h2 {{
        color: #1e3a8a;
        font-size: 15pt;
        border-bottom: 1px solid #e2e8f0;
        padding-bottom: 5px;
        margin-top: 20px;
        page-break-after: avoid;
    }}
    h3 {{
        color: #1e40af;
        font-size: 12pt;
        margin-top: 16px;
        page-break-after: avoid;
    }}
    h4 {{
        color: #3b82f6;
        font-size: 11pt;
        margin-top: 12px;
    }}
    p {{
        margin: 6px 0;
        text-align: justify;
    }}
    blockquote {{
        background: #f1f5f9;
        border-left: 4px solid #3b82f6;
        padding: 10px 14px;
        margin: 12px 0;
        color: #334155;
        font-style: italic;
        border-radius: 0 6px 6px 0;
    }}
    table {{
        width: 100%;
        border-collapse: collapse;
        margin: 14px 0;
        font-size: 9.5pt;
        page-break-inside: avoid;
    }}
    th, td {{
        border: 1px solid #cbd5e1;
        padding: 7px 10px;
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
        padding: 12px;
        border-radius: 6px;
        overflow-x: auto;
        font-family: "Consolas", "Courier New", monospace;
        font-size: 9pt;
        margin: 12px 0;
        page-break-inside: avoid;
    }}
    code {{
        background: #e2e8f0;
        color: #0f172a;
        padding: 2px 5px;
        border-radius: 4px;
        font-family: "Consolas", "Courier New", monospace;
        font-size: 9pt;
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
        margin: 20px 0;
    }}
    li {{
        margin: 4px 0;
    }}
    strong {{
        color: #0f172a;
    }}
    .badge {{
        display: inline-block;
        padding: 3px 8px;
        border-radius: 12px;
        font-size: 8pt;
        font-weight: bold;
        background: #dbeafe;
        color: #1e40af;
    }}
</style>
</head>
<body>
{body_content}
</body>
</html>
"""
    return html_doc

def generate_pdf_from_md(md_file, output_pdf):
    print(f"[*] Reading {md_file}...")
    with open(md_file, 'r', encoding='utf-8') as f:
        md_text = f.read()
        
    html_content = markdown_to_html(md_text, title=os.path.splitext(os.path.basename(md_file))[0])
    html_file = output_pdf.replace('.pdf', '.html')
    
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
        
    print(f"[+] Generated intermediate HTML: {html_file}")
    
    # Try Edge first, then Chrome
    browsers = [
        r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
        r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
        r'C:\Program Files\Google\Chrome\Application\chrome.exe'
    ]
    
    browser_exe = None
    for b in browsers:
        if os.path.exists(b):
            browser_exe = b
            break
            
    if not browser_exe:
        print("[-] No compatible browser found for headless PDF generation.")
        return False
        
    abs_html = os.path.abspath(html_file)
    abs_pdf = os.path.abspath(output_pdf)
    
    print(f"[*] Compiling to PDF via {os.path.basename(browser_exe)}...")
    cmd = [
        browser_exe,
        '--headless',
        '--disable-gpu',
        '--no-pdf-header-footer',
        f'--print-to-pdf={abs_pdf}',
        abs_html
    ]
    
    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(abs_pdf) and os.path.getsize(abs_pdf) > 0:
        print(f"[+] Successfully generated PDF: {abs_pdf} (Size: {os.path.getsize(abs_pdf)} bytes)")
        return True
    else:
        print(f"[-] PDF generation failed. Error: {res.stderr}")
        return False

if __name__ == '__main__':
    # Generate for Master Documentation
    generate_pdf_from_md('KAVACH_AI_MASTER_TECHNICAL_DOCUMENTATION.md', 'KAVACH_AI_MASTER_TECHNICAL_DOCUMENTATION.pdf')
    # Generate for Master Blueprint
    generate_pdf_from_md('SIH_2026_PS26184_MASTER_BLUEPRINT.md', 'SIH_2026_PS26184_MASTER_BLUEPRINT.pdf')
