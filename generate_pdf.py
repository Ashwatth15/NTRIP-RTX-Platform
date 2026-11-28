"""
PDF Generator that combines Section 0 and Section 1 on Page 1,
and produces exactly 12 pages (1 page per week) with compact diagrams,
fixed Week 2 flowchart syntax, and no blank pages.
"""

import os
import re
import subprocess
import markdown
import pypdf

WORKSPACE_DIR = os.path.dirname(os.path.abspath(__file__))
MD_PATH = os.path.join(WORKSPACE_DIR, "WEEKLY_PROGRESS_REPORTS.md")
HTML_PATH = os.path.join(WORKSPACE_DIR, "WEEKLY_PROGRESS_REPORTS.html")
PDF_PATH = os.path.join(WORKSPACE_DIR, "NTRIP_Major_Project_Weekly_Progress_Reports.pdf")
EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

def build_pdf():
    print(f"Reading markdown from: {MD_PATH}")
    with open(MD_PATH, "r", encoding="utf-8") as f:
        md_text = f.read()

    # Split strictly by `# Week \d+`
    sections = re.split(r'\n(?=# Week \d+)', md_text)
    
    header_sec = sections[0].strip()
    # Remove any trailing horizontal rule from header
    header_sec = re.sub(r'\n---+\s*$', '', header_sec).strip()
    week_sections = sections[1:]

    def mermaid_replacer(match):
        code = match.group(1).strip()
        return f'<div class="mermaid-container"><div class="mermaid">\n{code}\n</div></div>'

    html_pages = []
    
    # Page 1: Header + Week 1
    page1_md = header_sec + "\n\n<hr class='header-divider'/>\n\n" + week_sections[0].strip()
    page1_processed = re.sub(r'```mermaid\s*\n(.*?)\n```', mermaid_replacer, page1_md, flags=re.DOTALL)
    page1_html = markdown.markdown(page1_processed, extensions=['tables', 'fenced_code'])
    html_pages.append(f'<div class="week-page page-1">\n{page1_html}\n</div>')

    # Pages 2 to 12: Week 2 to Week 12
    for idx, w_md in enumerate(week_sections[1:], start=2):
        w_cleaned = w_md.strip()
        # Clean any trailing `---`
        w_cleaned = re.sub(r'\n---+\s*$', '', w_cleaned).strip()
        w_processed = re.sub(r'```mermaid\s*\n(.*?)\n```', mermaid_replacer, w_cleaned, flags=re.DOTALL)
        w_html = markdown.markdown(w_processed, extensions=['tables', 'fenced_code'])
        
        is_last = (idx == 12)
        cls_name = "week-page" if not is_last else "week-page last-page"
        html_pages.append(f'<div class="{cls_name} page-{idx}">\n{w_html}\n</div>')

    all_content_html = "\n".join(html_pages)

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>NTRIP Major Project - 12-Week Progress Reports</title>
  <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
  <script>
    mermaid.initialize({{
      startOnLoad: true,
      theme: 'default',
      securityLevel: 'loose',
      flowchart: {{
        useMaxWidth: true,
        htmlLabels: true
      }},
      themeVariables: {{
        fontFamily: "'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
        fontSize: '10px',
        primaryColor: '#e0f2fe',
        primaryBorderColor: '#0284c7',
        primaryTextColor: '#0f172a',
        lineColor: '#0369a1'
      }}
    }});
  </script>
  <style>
    @page {{
      size: A4 portrait;
      margin: 8mm 11mm 8mm 11mm;
    }}
    
    * {{
      box-sizing: border-box;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}

    body {{
      font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
      font-size: 8pt;
      line-height: 1.25;
      color: #1e293b;
      background-color: #ffffff;
      margin: 0;
      padding: 0;
    }}

    .week-page {{
      display: block;
      page-break-after: always;
      break-after: page;
      page-break-inside: avoid;
      break-inside: avoid;
      height: 280mm;
      max-height: 280mm;
      overflow: hidden;
      margin: 0;
      padding: 0;
    }}

    .week-page.last-page {{
      page-break-after: auto;
      break-after: auto;
    }}

    /* Top Document Header on Page 1 */
    .page-1 p:first-of-type {{
      font-size: 9pt;
      font-weight: 700;
      color: #0f172a;
      text-transform: uppercase;
      margin: 0 0 2px 0;
      line-height: 1.2;
    }}

    .header-divider {{
      border: none;
      border-top: 1.5px solid #0284c7;
      margin: 4px 0 6px 0;
    }}

    /* Week Headings */
    h1 {{
      color: #0f172a;
      font-size: 10.5pt;
      border-bottom: 2px solid #0284c7;
      padding-bottom: 2px;
      margin: 2px 0 4px 0;
      text-transform: uppercase;
      letter-spacing: 0.3px;
    }}

    h3 {{
      color: #0369a1;
      font-size: 8.5pt;
      margin: 3px 0 1px 0;
      font-weight: 700;
    }}

    p {{
      margin: 1.5px 0;
    }}

    /* Tables */
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 2px 0 4px 0;
      font-size: 7.5pt;
    }}

    th {{
      background-color: #f1f5f9;
      color: #0f172a;
      font-weight: 700;
      text-align: left;
      padding: 2px 5px;
      border: 1px solid #cbd5e1;
    }}

    td {{
      padding: 2px 5px;
      border: 1px solid #e2e8f0;
      vertical-align: middle;
    }}

    tr:nth-child(even) {{
      background-color: #f8fafc;
    }}

    /* Lists */
    ul {{
      margin: 1.5px 0 2px 14px;
      padding: 0;
    }}

    li {{
      margin-bottom: 1px;
    }}

    /* Code */
    code {{
      font-family: 'Consolas', monospace;
      font-size: 7.2pt;
      background-color: #f1f5f9;
      padding: 0 2px;
      border-radius: 2px;
      border: 1px solid #e2e8f0;
    }}

    /* Compact Mermaid diagrams container */
    .mermaid-container {{
      display: block;
      text-align: center;
      margin: 2px auto;
      padding: 2px;
      background: #fafafa;
      border: 1px solid #e2e8f0;
      border-radius: 4px;
      max-height: 85px;
      overflow: hidden;
      width: 100%;
    }}

    .mermaid {{
      text-align: center;
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100%;
    }}

    .mermaid svg {{
      max-height: 80px !important;
      max-width: 95% !important;
      height: auto !important;
      margin: 0 auto;
    }}

    strong {{
      color: #0f172a;
    }}
  </style>
</head>
<body>
  {all_content_html}
</body>
</html>
"""

    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(full_html)

    print("Launching Edge to generate PDF...")
    edge_args = [
        EDGE_PATH,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--virtual-time-budget=6000",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={PDF_PATH}",
        HTML_PATH
    ]

    subprocess.run(edge_args, capture_output=True, text=True)
    if os.path.exists(PDF_PATH):
        reader = pypdf.PdfReader(PDF_PATH)
        print(f"SUCCESS: PDF created at: {PDF_PATH} ({len(reader.pages)} pages, {os.path.getsize(PDF_PATH)/1024:.1f} KB)")
        for i, page in enumerate(reader.pages):
            lines = [l.strip() for l in page.extract_text().split("\n") if l.strip()]
            first_line = lines[0] if lines else "Empty"
            second_line = lines[1] if len(lines) > 1 else ""
            print(f"Page {i+1}: {first_line[:40]} | {second_line[:40]}")

if __name__ == "__main__":
    build_pdf()
