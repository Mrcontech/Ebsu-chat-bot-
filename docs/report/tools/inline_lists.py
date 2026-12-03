"""Turn short plain bullet lists (no bold items, all items short) into running prose."""
import re, sys
from pathlib import Path

def join(items):
    items = [re.sub(r"[;.]$", "", i.strip()) for i in items]
    if len(items) == 1:
        return items[0]
    return "; ".join(items[:-1]) + "; and " + items[-1] if any("," in i for i in items) else ", ".join(items[:-1]) + " and " + items[-1]

def convert(text, max_len=110):
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        if lines[i].startswith("- ") and out and out[-1].rstrip().endswith(":") and not out[-1].startswith(("- ", "  ", "|")):
            j = i
            items = []
            while j < len(lines) and lines[j].startswith("- "):
                items.append(lines[j][2:]); j += 1
            nested = j < len(lines) and lines[j].startswith("  ")
            if not nested and all(len(x) <= max_len and "**" not in x for x in items) and len(items) >= 2:
                lead = out.pop().rstrip()[:-1]
                end = "." 
                out.append(f"{lead}: {join(items)}{end}")
                i = j
                continue
        out.append(lines[i]); i += 1
    return "\n".join(out)

for f in sys.argv[1:]:
    p = Path(f); s = p.read_text(); n = convert(s)
    print(f, s.count("\n- "), "->", n.count("\n- "))
    p.write_text(n)
