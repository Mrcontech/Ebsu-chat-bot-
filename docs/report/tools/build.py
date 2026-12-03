"""Builds the report (v2) as Word + PDF from src/*.md.

python3 tools/build.py
"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

sys.path.insert(0, str(Path(__file__).parent))
from extract import TEXT, between, table  # noqa: E402

HERE = Path(__file__).resolve().parents[1]
SRC = HERE / "src"
OUT_DOCX = HERE / "EBSU_Enquiry_Bot_Project_Report_v2.docx"
OUT_PDF = HERE / "EBSU_Enquiry_Bot_Project_Report_v2.pdf"
REFERENCE = HERE / "original_v1.docx"
TEXT_WIDTH_IN = 8.27 - 1.5 - 1.0
FILES = ["00_front.md", "01_introduction.md", "02_literature.md", "03_analysis_methodology.md",
         "04_design_implementation.md", "05_testing_results.md", "06_conclusion.md", "07_references.md", "08_appendices.md"]

MEDIA = {57: "fig_architecture", 61: "fig_use_case", 65: "fig_context_dfd", 68: "fig_level1_dfd", 72: "fig_flowchart",
         76: "fig_sequence", 81: "fig_erd", 108: "res_headline", 112: "chart_baselines", 116: "chart_by_topic",
         119: "chart_confusion", 123: "chart_by_style", 127: "chart_threshold"}

PAGEBREAK = r"""
function RawBlock(el)
  if el.format:match('tex') and el.text:match('^\\newpage') then
    return pandoc.RawBlock('openxml', '<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
  end
end
"""


def clean_block(md: str) -> str:
    """Tidy a block lifted from the v1 markdown."""
    md = re.sub(r"\./media/rId(\d+)\.png", lambda m: f"figures/{MEDIA[int(m.group(1))]}.png", md)
    md = re.sub(r'\{width="([\d.]+)in"[^}]*\}', lambda m: "{width=%.1fin}" % min(float(m.group(1)), 6.0), md)
    lines = md.split("\n")
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"!\[(.*)\]\(", line)
        if m:
            out.append(line)
            # drop the duplicated caption paragraph after an image
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and lines[j].strip() == m.group(1).strip():
                i = j + 1
                continue
            i += 1
            continue
        out.append(line)
        i += 1
    md = "\n".join(out) + "\n"
    # tables: "Table X: cap" paragraph + table + ": Table X: cap"  ->  "Table: Table X: cap" + table
    def fix_table(m):
        cap, body = m.group(1), m.group(2)
        body_lines = body.replace("**", "").split("\n")
        ncol = body_lines[0].count("|") - 1
        body_lines[1] = "|" + "---|" * ncol
        return f"Table: {cap}\n\n" + "\n".join(body_lines) + "\n"
    md = re.sub(r"^(Table [A-Z0-9]+\.\d+: [^\n]+)\n\n(\|(?:[^\n]+\n)+)\n: [^\n]+\n", fix_table, md, flags=re.M)
    return md


def expand(md: str) -> str:
    md = re.sub(r"\{\{table:([^|]+)\|([^}]+)\}\}", lambda m: table(m.group(1), m.group(2)), md)
    md = re.sub(r"\{\{between:([^|]+)\|([^}]+)\}\}", lambda m: clean_block(between(m.group(1), m.group(2))), md)
    return md


def renumber(md: str, mapping: list[tuple[str, str]]) -> str:
    for old, new in mapping:
        md = md.replace(old, new)
    return md


# ---------------------------------------------------------------- post-processing of the Word file
def table_borders(tbl):
    pr = tbl._tbl.tblPr
    for old in pr.findall(qn("w:tblBorders")):
        pr.remove(old)
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:space"), "0"); e.set(qn("w:color"), "808080")
        b.append(e)
    pr.append(b)


def column_widths(tbl):
    char_w, pad = 0.072, 0.22
    mins, prefs = [], []
    for c in range(len(tbl.columns)):
        texts = [row.cells[c].text for row in tbl.rows if c < len(row.cells)]
        lengths = [len(t) for t in texts] or [0]
        lw = max((len(w) for t in texts for w in t.split()), default=3)
        low = max(0.42, lw * char_w + pad)
        if max(lengths) <= 14:
            low = max(low, max(lengths) * char_w + pad)
        mins.append(low)
        avg = sum(lengths) / len(lengths)
        prefs.append(max(low, (0.5 * min(max(lengths), 50) + 0.5 * avg) * char_w + pad))
    W = TEXT_WIDTH_IN
    if sum(prefs) <= W:
        return [p * W / sum(prefs) for p in prefs]
    if sum(mins) >= W:
        return [m * W / sum(mins) for m in mins]
    flex = [p - m for p, m in zip(prefs, mins)]
    spare = W - sum(mins)
    return [m + spare * f / sum(flex) for m, f in zip(mins, flex)]


def format_table(tbl):
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_borders(tbl)
    widths = column_widths(tbl)
    for gc, w in zip(tbl._tbl.tblGrid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(int(w * 1440)))
    pr = tbl._tbl.tblPr
    for el in pr.findall(qn("w:tblW")):
        el.set(qn("w:type"), "dxa"); el.set(qn("w:w"), str(int(TEXT_WIDTH_IN * 1440)))
    lay = pr.find(qn("w:tblLayout"))
    if lay is None:
        lay = OxmlElement("w:tblLayout"); pr.append(lay)
    lay.set(qn("w:type"), "fixed")
    for r, row in enumerate(tbl.rows):
        if r == 0:
            h = OxmlElement("w:tblHeader"); h.set(qn("w:val"), "true"); row._tr.get_or_add_trPr().append(h)
        for c, cell in enumerate(row.cells):
            if c < len(widths):
                cell.width = Inches(widths[c])
            for p in cell.paragraphs:
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.line_spacing = 1.0
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.first_line_indent = None
                for run in p.runs:
                    run.font.size = Pt(9 if len(widths) >= 5 else 10)
                    if r == 0:
                        run.font.bold = True


def split_chapter_heading(p):
    m = re.match(r"^CHAPTER (\w+):\s*(.+)$", p.text.strip())
    if not m:
        return
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    a = p.add_run(f"CHAPTER {m.group(1)}"); a.add_break(); p.add_run(m.group(2))


def add_toc_entries(doc, entries, marker="[[TOC]]"):
    """Replace a placeholder paragraph with static, tab-aligned entries."""
    target = next(p for p in doc.paragraphs if p.text.strip() == marker)
    right = Inches(TEXT_WIDTH_IN)
    for level, text, page in entries:
        new = target.insert_paragraph_before()
        pf = new.paragraph_format
        pf.tab_stops.add_tab_stop(right, WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        pf.line_spacing = 1.15
        pf.space_after = Pt(5 if level == 1 else 2)
        pf.space_before = Pt(6 if level == 1 else 0)
        indent = {1: 0.0, 2: 0.3, 3: 0.0}[level]
        pf.left_indent = Inches(indent + (0.0 if level != 1 else 0))
        pf.first_line_indent = Inches(0)
        pf.right_indent = Inches(0.45)
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = new.add_run(f"{text}\t{page}")
        run.font.size = Pt(12)
        run.font.bold = level == 1
        run.font.name = "Times New Roman"
    target._element.getparent().remove(target._element)


def postprocess(path: Path, toc_entries, lot=(), lof=()):
    doc = Document(str(path))
    for p in doc.paragraphs:
        name = p.style.name
        if name == "Heading 1" or (name == "Heading 2" and p.text.startswith("Appendix") and not p.text.startswith("Appendix A")):
            p.paragraph_format.page_break_before = True
        if name == "Heading 1":
            split_chapter_heading(p)
    for t in doc.tables:
        format_table(t)
    limit = Inches(TEXT_WIDTH_IN)
    for s in doc.inline_shapes:
        s.width = int(s.width * 0.78); s.height = int(s.height * 0.78)
        if s.width > limit:
            r = limit / s.width
            s.width = int(s.width * r); s.height = int(s.height * r)
    for p in doc.paragraphs:
        if p.style.name in ("Heading 2", "Heading 3"):
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(2)
        if p.style.name == "Image Caption":
            p.paragraph_format.space_after = Pt(6)
        if p.style.name in ("Body Text", "First Paragraph"):
            p.paragraph_format.space_after = Pt(3)
        if p.style.name == "Reference":
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_after = Pt(3)
            for r in p.runs:
                r.font.size = Pt(11)
        if p.style.name == "Compact":
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(1)
        if p.style.name == "Source Code":
            p.paragraph_format.line_spacing = 1.0
            for r in p.runs:
                r.font.size = Pt(8)
    # abstract: single spacing
    for p in doc.paragraphs:
        if p.style.name == "Abstract":
            p.paragraph_format.line_spacing = 1.0
    add_toc_entries(doc, toc_entries)
    add_toc_entries(doc, [(3, t, p) for t, p in lot], "[[LOT]]")
    add_toc_entries(doc, [(3, t, p) for t, p in lof], "[[LOF]]")
    doc.save(str(path))


def headings_from_markdown(md: str):
    out = []
    for line in md.split("\n"):
        m = re.match(r"^(#{1,2}) (.+)$", line)
        if m:
            level = len(m.group(1))
            text = m.group(2).strip()
            if level == 1:
                text = text.replace(": ", ": ")
            out.append((level, text))
    return out


def page_numbers(pdf: Path, heads):
    """Find the page on which each heading starts, searching forward in order."""
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
    pages = [re.sub(r"\s+", " ", p) for p in txt.split("\f")]
    result, start = [], 0
    for level, text in heads:
        key = text
        if level == 1 and text.startswith("CHAPTER"):
            m = re.match(r"CHAPTER (\w+): (.+)", text)
            key = f"CHAPTER {m.group(1)} {m.group(2)}"
        key = re.sub(r"\s+", " ", key)
        found = None
        for i in range(start, len(pages)):
            if key in pages[i] and not re.search(re.escape(key) + r" ?\.{3,}", pages[i]):
                found = i
                break
        if found is None:
            found = start
        result.append(found + 1)
        start = found
    return result


def to_pdf(docx: Path, outdir: Path):
    with tempfile.TemporaryDirectory() as prof:
        subprocess.run(["soffice", f"-env:UserInstallation=file://{prof}", "--headless", "--convert-to", "pdf",
                        "--outdir", str(outdir), str(docx)], check=True, capture_output=True, timeout=600)
    return outdir / (docx.stem + ".pdf")


def build_once(md: str, toc_entries, lot=(), lof=()) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "report.md").write_text(md, encoding="utf-8")
        (tmp / "pb.lua").write_text(PAGEBREAK)
        subprocess.run(["pandoc", str(tmp / "report.md"), "-f", "markdown+autolink_bare_uris+lists_without_preceding_blankline",
                        "-t", "docx", "--reference-doc", str(REFERENCE), "--lua-filter", str(tmp / "pb.lua"),
                        "--resource-path", str(HERE), "-o", str(OUT_DOCX)], check=True, cwd=HERE)
    postprocess(OUT_DOCX, toc_entries, lot, lof)


def caption_pages(pdf: Path, captions, first_page):
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
    pages = [re.sub(r"\s+", " ", p) for p in txt.split("\f")]
    out, start = [], first_page
    for c in captions:
        key = re.sub(r"\s+", " ", c)[:60]
        found = next((i for i in range(start, len(pages)) if key in pages[i]), None)
        if found is None:
            found = next((i for i in range(first_page, len(pages)) if key in pages[i]), start)
        out.append(found + 1)
        start = found
    return out


def main():
    parts = []
    for f in FILES:
        raw = (SRC / f).read_text(encoding="utf-8")
        mapping = []
        m = re.search(r"<!-- renumber:(.*?)-->", raw, re.S)
        if m:
            raw = raw.replace(m.group(0), "")
            mapping = [tuple(x.strip() for x in l.split("=>")) for l in m.group(1).strip().splitlines() if "=>" in l]
        text = expand(raw)
        for old, new in mapping:
            if old.startswith("re:"):
                text = re.sub(old[3:], new.replace("\\n", "\n"), text, flags=re.M)
            else:
                text = text.replace(old, new.replace("\\n", "\n"))
        if f != "08_appendices.md":
            text = text.replace("Appendix C", "Appendix A").replace("Appendix D", "Appendix B")
        parts.append(text.strip() + "\n")
    md = "\n\n".join(parts)
    fixes = SRC / "renumber.txt"
    if fixes.exists():
        mapping = [tuple(l.split(" => ")) for l in fixes.read_text().splitlines() if " => " in l]
        md = renumber(md, mapping)
    (HERE / "build_combined.md").write_text(md)
    heads = headings_from_markdown(md)
    tables = re.findall(r"^Table: (Table [0-9]+\.\d+: .+)$", md, flags=re.M)
    figures = re.findall(r"^!\[(Figure [0-9]+\.\d+: [^\]]+)\]", md, flags=re.M)
    entries = [(lvl, txt, "0") for lvl, txt in heads]
    build_once(md, entries, [(t, "0") for t in tables], [(f, "0") for f in figures])
    with tempfile.TemporaryDirectory() as tmp:
        pdf = to_pdf(OUT_DOCX, Path(tmp))
        pages = page_numbers(pdf, heads)
        first = pages[0] - 1
        tpages = caption_pages(pdf, tables, first)
        fpages = caption_pages(pdf, figures, first)
    entries = [(lvl, txt, str(pg)) for (lvl, txt), pg in zip(heads, pages)]
    build_once(md, entries, list(zip(tables, map(str, tpages))), list(zip(figures, map(str, fpages))))
    pdf = to_pdf(OUT_DOCX, HERE)
    print("wrote", OUT_DOCX.name, pdf.name)


if __name__ == "__main__":
    main()
