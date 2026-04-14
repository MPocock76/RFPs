#!/usr/bin/env python3
"""Extract text from RFP submissions (PDF and Word) into searchable markdown files."""

import os
import sys

SUBMISSIONS_DIR = os.path.join(os.path.dirname(__file__), "submissions")
EXTRACTED_DIR = os.path.join(os.path.dirname(__file__), "extracted")

os.makedirs(EXTRACTED_DIR, exist_ok=True)

def extract_pdf(path):
    from pdfminer.high_level import extract_text
    return extract_text(path)

def extract_docx(path):
    import docx
    doc = docx.Document(path)
    paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
    return "\n\n".join(paragraphs)

def process_file(fname):
    src = os.path.join(SUBMISSIONS_DIR, fname)
    name, ext = os.path.splitext(fname)
    out_path = os.path.join(EXTRACTED_DIR, f"{name}.md")

    print(f"Processing: {fname}")

    try:
        if ext.lower() == ".pdf":
            text = extract_pdf(src)
        elif ext.lower() in (".docx", ".doc"):
            text = extract_docx(src)
        else:
            print(f"  Skipping unsupported format: {ext}")
            return

        with open(out_path, "w") as f:
            f.write(f"# {name}\n\n")
            f.write(f"_Source: {fname}_\n\n")
            f.write("---\n\n")
            f.write(text.strip())

        print(f"  Saved to extracted/{name}.md")

    except Exception as e:
        print(f"  Error: {e}")

# Process all files or a specific one passed as argument
if len(sys.argv) > 1:
    process_file(sys.argv[1])
else:
    files = sorted(os.listdir(SUBMISSIONS_DIR))
    if not files:
        print("No files found in submissions/ — drop your RFP files in there and run again.")
    for fname in files:
        if not fname.startswith("."):
            process_file(fname)

print("\nDone.")
