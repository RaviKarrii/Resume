# Resume

My resume, as markdown source plus a generated PDF.

- `resume.md` — the only file to edit
- `Ravi Karri - Resume.pdf` — generated from `resume.md`, committed so it can be linked directly
- `style.css` — print styling (A4, single column, ATS-friendly)
- `build.py` / `build.sh` — markdown → PDF via WeasyPrint

## Editing

```bash
./build.sh          # regenerates "Ravi Karri - Resume.pdf"
```

`build.sh` creates a `.venv` and installs `requirements.txt` on first run (needs `uv`).
Commit `resume.md` and the regenerated PDF together.

## Layout notes

- One page, A4, ~9pt Liberation Sans, no tables, no images, no colour blocks — plain text
  parses cleanly in ATS systems.
- Structure is driven by markdown headings: `#` name, `##` sections, `###` employers,
  `**bold**` role lines, `*italic*` project lines, `-` bullets.
- The certifications list is rendered in two columns; `build.py` picks it up from
  `TWO_COLUMN_SECTIONS` by heading name.
