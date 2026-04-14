# RFPs Toolkit

## What this repo is

A library of RFP submissions made by Envisia Learning, used to search for relevant content when writing new RFPs.

## Folder structure

- `submissions/` — original RFP files (PDF and Word). These are the source documents.
- `extracted/` — plain text versions of each RFP, converted to markdown. This is what you search and draw from.

## How to add a new RFP

1. Drop the file (PDF or .docx) into `submissions/`
2. Run: `python3 extract.py`
3. The extracted text will appear in `extracted/` as a markdown file

## How to use when writing a new RFP

When Matt asks for help with an RFP, read the relevant files in `extracted/` to find:
- How Envisia has described its methodology in past submissions
- Relevant case studies or proof points used previously
- Pricing or commercial language used before
- Section structures that have worked well

## What NOT to commit

- Do not commit files containing confidential client pricing or personal data unless Matt confirms it's fine to do so.
