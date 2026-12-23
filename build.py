#!/usr/bin/env python3
"""Build the resume PDF from resume.md.

    ./build.sh          # or: ./.venv/bin/python build.py

Edit resume.md, run this, commit both resume.md and the regenerated PDF.
"""

from pathlib import Path

import re

import markdown
from weasyprint import CSS, HTML

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "resume.md"
STYLESHEET = ROOT / "style.css"
OUTPUT = ROOT / "Ravi Karri - Resume.pdf"

# Sections whose bullet list is rendered in two columns to save vertical space.
TWO_COLUMN_SECTIONS = ("Certifications",)
TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Ravi Shanker Reddy Karri — Resume</title>
<meta name="author" content="Ravi Shanker Reddy Karri">
<meta name="description" content="Resume of Ravi Shanker Reddy Karri — project lead, Java, cloud and release engineering.">
<style>{css}</style>
</head>
<body>
{body}
</body>
</html>
"""


def apply_two_column_lists(body: str) -> str:
    """Tag the bullet list under any TWO_COLUMN_SECTIONS heading with class="cols"."""
    for heading in TWO_COLUMN_SECTIONS:
        body = re.sub(
            rf"(<h2>{re.escape(heading)}[^<]*</h2>\s*)<ul>",
            r'\1<ul class="cols">',
            body,
        )
    return body


def main() -> None:
    body = markdown.markdown(
        SOURCE.read_text(encoding="utf-8"),
        extensions=["extra", "sane_lists"],
    )
    body = apply_two_column_lists(body)
    html = TEMPLATE.format(css=STYLESHEET.read_text(encoding="utf-8"), body=body)

    document = HTML(string=html, base_url=str(ROOT)).render(
        stylesheets=[CSS(filename=str(STYLESHEET))]
    )
    document.write_pdf(str(OUTPUT))

    size_kb = OUTPUT.stat().st_size / 1024
    print(f"wrote {OUTPUT.name}: {len(document.pages)} page(s), {size_kb:.0f} KB")


if __name__ == "__main__":
    main()
