import os
import subprocess
import html
import re
import pypdf

def markdown_to_compact_html(md_text, title="Project Kavach-AI Master Specification"):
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
            item_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html.escape(item_text))
            item_text = re.sub(r'`(.*?)`', r'<code>\1</code>', item_text)
            html_lines.append(f'<li>{item_text}</li>')
        elif line.strip():
            p_text = html.escape(line)
            p_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', p_text)
            p_text = re.sub(r'`(.*?)`', r'<code>\1</code>', p_text)
            html_lines.append(f'<p>{p_text}</p>')
        else:
            # omit excessive blank lines for compact page count
            pass
            
    body_content = '\n'.join(html_lines)
    
    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{title}</title>
<style>
    @page {{
        size: A4 portrait;
        margin: 12mm 12mm 12mm 12mm;
        @bottom-right {{
            content: "Page " counter(page);
            font-size: 8pt;
            color: #64748b;
        }}
        @bottom-left {{
            content: "PROJECT KAVACH-AI | MHA / I4C - SIH 2026";
            font-size: 8pt;
            color: #64748b;
        }}
    }}
    body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
        color: #0f172a;
        line-height: 1.35;
        font-size: 9pt;
        background: #ffffff;
        margin: 0;
        padding: 0;
    }}
    h1 {{
        color: #0f172a;
        font-size: 14pt;
        border-bottom: 2px solid #2563eb;
        padding-bottom: 4px;
        margin-top: 14px;
        margin-bottom: 6px;
    }}
    h2 {{
        color: #1e3a8a;
        font-size: 11.5pt;
        border-bottom: 1px solid #cbd5e1;
        padding-bottom: 2px;
        margin-top: 10px;
        margin-bottom: 4px;
        page-break-after: avoid;
    }}
    h3 {{
        color: #1e40af;
        font-size: 9.5pt;
        margin-top: 8px;
        margin-bottom: 3px;
        page-break-after: avoid;
    }}
    h4 {{
        color: #3b82f6;
        font-size: 9pt;
        margin-top: 6px;
        margin-bottom: 2px;
    }}
    p {{
        margin: 3px 0;
        text-align: justify;
    }}
    blockquote {{
        background: #f1f5f9;
        border-left: 3px solid #2563eb;
        padding: 5px 10px;
        margin: 6px 0;
        color: #334155;
        font-size: 8.5pt;
        border-radius: 0 4px 4px 0;
    }}
    table {{
        width: 100%;
        border-collapse: collapse;
        margin: 6px 0;
        font-size: 8pt;
        page-break-inside: avoid;
    }}
    th, td {{
        border: 1px solid #cbd5e1;
        padding: 3px 6px;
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
        padding: 6px 10px;
        border-radius: 4px;
        font-family: "Consolas", "Courier New", monospace;
        font-size: 7.5pt;
        margin: 6px 0;
        line-height: 1.25;
        page-break-inside: avoid;
    }}
    code {{
        background: #e2e8f0;
        color: #0f172a;
        padding: 1px 3px;
        border-radius: 3px;
        font-family: "Consolas", "Courier New", monospace;
        font-size: 8pt;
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
        margin: 8px 0;
    }}
    li {{
        margin: 2px 0;
    }}
    ul, ol {{
        margin: 3px 0;
        padding-left: 18px;
    }}
</style>
</head>
<body>
{body_content}
</body>
</html>
"""
    return html_doc

def build_target_page_pdf(md_path, target_pdf_path):
    with open(md_path, 'r', encoding='utf-8') as f:
        md_text = f.read()
        
    html_content = markdown_to_compact_html(md_text)
    html_path = target_pdf_path.replace('.pdf', '.html')
    
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
        
    browser = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
    if not os.path.exists(browser):
        browser = r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'
        
    cmd = [
        browser,
        '--headless',
        '--disable-gpu',
        '--no-pdf-header-footer',
        f'--print-to-pdf={os.path.abspath(target_pdf_path)}',
        os.path.abspath(html_path)
    ]
    
    subprocess.run(cmd, capture_output=True, text=True)
    
    reader = pypdf.PdfReader(target_pdf_path)
    num_pages = len(reader.pages)
    print(f"Generated PDF: {target_pdf_path} -> EXACT PAGE COUNT: {num_pages} PAGES")
    return num_pages

if __name__ == '__main__':
    build_target_page_pdf('KAVACH_AI_MASTER_TECHNICAL_DOCUMENTATION.md', 'KAVACH_AI_MASTER_TECHNICAL_DOCUMENTATION_12_PAGES.pdf')
