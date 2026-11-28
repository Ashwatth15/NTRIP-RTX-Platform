import pypdf

reader = pypdf.PdfReader('NTRIP_Project_Report.pdf')
print(f"Total Pages: {len(reader.pages)}")

for i, page in enumerate(reader.pages):
    txt = page.extract_text() or ""
    lines = [l.strip() for l in txt.split("\n") if l.strip()]
    first_few = " | ".join(lines[:3]) if lines else "EMPTY PAGE"
    print(f"--- Page {i+1} ({len(lines)} lines) ---")
    print(first_few[:120])
    for l in lines:
        if any(keyword in l for keyword in ["CHAPTER", "Figure ", "Table ", "DECLARATION", "APPROVAL", "CERTIFICATE", "Acknowledgement", "Project Timeline", "List of", "TABLE OF CONTENTS", "APPENDIX"]):
            print(f"    * {l[:80]}")
