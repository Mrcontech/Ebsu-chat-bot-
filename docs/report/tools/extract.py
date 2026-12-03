"""Helpers to lift blocks (tables, paragraphs) out of the v1 report markdown."""
import re
from pathlib import Path
SRC = Path(__file__).resolve().parents[3] / "work" / "original.md"
TEXT = SRC.read_text()

def between(start, end):
    i = TEXT.index(start)
    j = len(TEXT) if end == "<<END>>" else TEXT.index(end, i + len(start))
    return TEXT[i + len(start):j].strip("\n")

def table(caption_start, new_caption):
    """Return the pipe table whose caption line starts with caption_start, with a new caption."""
    i = TEXT.index(": " + caption_start)
    block = TEXT[:i].rstrip("\n")
    start = block.rfind("\n\n") + 2
    tbl = block[start:]
    tbl = tbl.replace("**", "")
    # normalise separator row
    lines = tbl.splitlines()
    ncol = lines[0].count("|") - 1
    lines[1] = "|" + "---|" * ncol
    return f"Table: {new_caption}\n\n" + "\n".join(lines)
