import re

with open('generate_final_project_report.py', 'r', encoding='utf-8') as f:
    text = f.read()

figs = re.findall(r'<div class="figure-title">(.*?)</div>', text)
print(f'Total figures: {len(figs)}')
for fig in figs:
    print('  -', fig)

tables = re.findall(r'<b>(Table \d+:.*?)</b>', text)
print(f'Total tables: {len(tables)}')
for t in tables:
    print('  -', t)
