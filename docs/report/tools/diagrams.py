"""Draws the new report diagrams as SVG (rendered to PNG by render.sh)."""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parents[1] / "figures" / "svg"
INK, INK2, LINE = "#2a2522", "#625952", "#8c827a"
ACCENT, SOFT, NEUTRAL, WHITE, FIELD = "#b84a20", "#fbe7dd", "#f4eee8", "#ffffff", "#fbf9f7"


class Svg:
    def __init__(self, w, h, title):
        self.w, self.h, self.parts = w, h, []
        if title:
            self.text(w / 2, 30, title, 19, 700)

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=14, weight=400, fill=INK, anchor="middle", italic=False):
        lines = str(s).split("\n")
        dy0 = -(len(lines) - 1) * size * 0.62
        st = ' font-style="italic"' if italic else ""
        for i, line in enumerate(lines):
            self.add(f'<text x="{x}" y="{y + dy0 + i * size * 1.24:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
                     f'text-anchor="{anchor}" dominant-baseline="middle"{st}>{escape(line)}</text>')

    def rect(self, x, y, w, h, fill=WHITE, stroke=INK, rx=10, sw=1.5, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def box(self, x, y, w, h, label, fill=WHITE, stroke=INK, size=14, weight=600, sub=None, rx=10, sub_size=None):
        self.rect(x, y, w, h, fill, stroke, rx)
        if sub:
            ss = sub_size or size - 2
            n = len(sub.split("\n"))
            self.text(x + w / 2, y + h / 2 - n * ss * 0.62, label, size, weight)
            self.text(x + w / 2, y + h / 2 + size * 0.62 + 2, sub, ss, 400, INK2)
        else:
            self.text(x + w / 2, y + h / 2, label, size, weight)

    def line(self, pts, stroke=INK, sw=1.5, arrow=True, both=False, dash=None):
        d = " ".join(f"{x},{y}" for x, y in pts)
        m = ' marker-end="url(#a)"' if arrow else ""
        if both:
            m += ' marker-start="url(#b)"'
        if dash:
            m += f' stroke-dasharray="{dash}"'
        self.add(f'<polyline points="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{m}/>')

    def label(self, x, y, s, size=12.5, anchor="middle", fill=INK2):
        self.text(x, y, s, size, 400, fill, anchor)

    def diamond(self, cx, cy, w, h, label, size=13):
        self.add(f'<polygon points="{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}" fill="{SOFT}" stroke="{INK}" stroke-width="1.5"/>')
        self.text(cx, cy, label, size, 600)

    def actor(self, x, y, name):
        self.add(f'<g stroke="{INK}" stroke-width="1.8" fill="none"><circle cx="{x}" cy="{y}" r="12"/>'
                 f'<line x1="{x}" y1="{y + 12}" x2="{x}" y2="{y + 46}"/><line x1="{x - 22}" y1="{y + 24}" x2="{x + 22}" y2="{y + 24}"/>'
                 f'<line x1="{x}" y1="{y + 46}" x2="{x - 17}" y2="{y + 72}"/><line x1="{x}" y1="{y + 46}" x2="{x + 17}" y2="{y + 72}"/></g>')
        self.text(x, y + 90, name, 14, 700)

    def cylinder(self, x, y, w, h, label, sub=None, fill=NEUTRAL):
        ry = 9
        self.add(f'<path d="M{x},{y + ry} A{w / 2},{ry} 0 0 1 {x + w},{y + ry} V{y + h - ry} A{w / 2},{ry} 0 0 1 {x},{y + h - ry} Z" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>'
                 f'<path d="M{x},{y + ry} A{w / 2},{ry} 0 0 0 {x + w},{y + ry}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
        if sub:
            self.text(x + w / 2, y + h / 2 - 30, label, 13.5, 700)
            self.text(x + w / 2, y + h / 2 + 10, sub, 11.5, 400, INK2)
        else:
            self.text(x + w / 2, y + h / 2 + 4, label, 13.5, 700)

    def save(self, name):
        OUT.mkdir(parents=True, exist_ok=True)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
               "<defs><style>text{font-family:'Liberation Sans','DejaVu Sans',Arial,sans-serif}</style>"
               f'<marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>'
               f'<marker id="b" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>'
               f'</defs><rect width="{self.w}" height="{self.h}" fill="#ffffff"/>' + "".join(self.parts) + "</svg>")
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
        print("wrote", name)


# ------------------------------------------------------------------ chapter 2
def conceptual():
    s = Svg(1100, 640, "Conceptual framework of the study")
    cols = [(30, "INPUTS"), (390, "PROCESS (retrieval-based chatbot)"), (790, "OUTPUTS")]
    for x, t in cols:
        s.text(x + (140 if x != 390 else 180), 72, t, 14, 700, ACCENT)
    s.box(30, 100, 280, 80, "Student enquiry", sub="English, Nigerian Pidgin,\nSMS shorthand, typos", fill=NEUTRAL)
    s.box(30, 210, 280, 80, "Official EBSU information", sub="ebsu.edu.ng and its portals\n(curated, source-cited)", fill=NEUTRAL)
    s.box(30, 320, 280, 80, "Staff knowledge", sub="new answers, wordings,\noffice contacts", fill=NEUTRAL)
    steps = [("Text normalisation", "Pidgin/SMS lexicon, spelling correction"),
             ("Meaning similarity", "sentence embeddings (all-MiniLM-L6-v2)"),
             ("Spelling similarity", "character 3-5-gram TF-IDF"),
             ("Hybrid score + threshold", "0.6 x meaning + 0.4 x spelling; answer if >= 0.51")]
    y = 100
    for i, (t, sub) in enumerate(steps):
        s.box(390, y, 360, 64, t, sub=sub, fill=SOFT if i == 3 else WHITE)
        if i < 3:
            s.line([(570, y + 64), (570, y + 84)])
        y += 84
    s.box(790, 100, 280, 80, "Sourced answer", sub="stored answer + official page", fill=NEUTRAL)
    s.box(790, 210, 280, 80, "Office referral (fallback)", sub="when the score is below 0.51", fill=NEUTRAL)
    s.box(790, 320, 280, 80, "Chat log and review queue", sub="what students ask; gaps to fill", fill=NEUTRAL)
    for yy in (140, 250, 360):
        s.line([(310, yy), (388, yy if yy < 360 else 340)])
    s.line([(750, 340), (788, 140)])
    s.line([(750, 345), (788, 250)])
    s.line([(750, 350), (788, 360)])
    # feedback loop
    s.line([(930, 400), (930, 450), (170, 450), (170, 402)], stroke=ACCENT, dash="6 5")
    s.label(550, 465, "Feedback: unanswered questions become new answers or wordings (the knowledge base grows)", 13, fill=ACCENT)
    # acceptance
    s.rect(30, 500, 1040, 110, NEUTRAL, LINE, 12, 1.2, dash="5 4")
    s.text(550, 525, "Outcome measured (Technology Acceptance Model and evaluation)", 14, 700)
    for i, (t, sub) in enumerate([("Answer accuracy", "top-1, fallback, out-of-scope rejection"),
                                   ("Perceived usefulness", "SUS and usefulness items"),
                                   ("Perceived ease of use", "SUS and task completion"),
                                   ("Acceptance / use", "students rely on official answers")]):
        s.box(50 + i * 255, 545, 235, 54, t, sub=sub, size=13)
    s.save("fig_conceptual_framework")


# ------------------------------------------------------------------ chapter 3
def methodology():
    s = Svg(1000, 470, "Iterative prototyping methodology used in the study")
    items = [("1. Requirements", "enquiry topics, users,\nofficial sources"), ("2. Quick design", "architecture,\nknowledge base model"),
             ("3. Build prototype", "matching engine,\ninterfaces"), ("4. Test", "development set:\n142 questions"),
             ("5. Refine", "lexicon, wordings,\nthreshold, guard")]
    pos = [(80, 90), (400, 90), (720, 90), (560, 250), (240, 250)]
    for (t, sub), (x, y) in zip(items, pos):
        s.box(x, y, 210, 86, t, sub=sub, size=14, fill=WHITE if t[0] != "4" else SOFT)
    s.line([(290, 133), (398, 133)])
    s.line([(610, 133), (718, 133)])
    s.line([(825, 176), (825, 293), (772, 293)])
    s.line([(560, 293), (452, 293)])
    s.line([(345, 250), (345, 220), (185, 220), (185, 178)])
    s.label(265, 205, "next cycle", 12.5)
    s.line([(665, 336), (665, 380)], stroke=ACCENT)
    s.box(520, 382, 290, 64, "6. Final evaluation", sub="282 held-out test questions, run once", fill=NEUTRAL)
    s.line([(810, 414), (858, 414)], stroke=ACCENT)
    s.box(860, 382, 120, 64, "7. Deploy", sub="one command,\noffline", fill=NEUTRAL, size=14)
    s.save("fig_methodology")


def existing_system():
    s = Svg(1100, 640, "Existing system: how EBSU students obtain information today")
    s.actor(90, 270, "Student")
    chans = [
        (300, 70, "EBSU main website", "ebsu.edu.ng: news, notices,\nadmission and faculty pages"),
        (300, 180, "Separate online portals", "EBSU Portal, Registration Portal,\nTranscript Portal, services, LMS"),
        (300, 290, "University offices", "Admission Unit, Bursary, Registry,\nICT Centre, SPGS (in person)"),
        (300, 400, "Telephone and e-mail", "only some offices publish contacts"),
        (300, 510, "Informal channels", "friends, senior students,\nsocial media groups"),
    ]
    for x, y, t, sub in chans:
        s.box(x, y, 330, 82, t, sub=sub, fill=NEUTRAL if y != 510 else WHITE)
        s.line([(140, 300), (298, y + 41)], arrow=True, stroke=LINE)
    s.text(215, 618, "The student must choose a channel and may try several", 12.5, 400, INK2)
    probs = [(90, "Scattered: the answer may be on any of\nsix sites or in an office"),
             (190, "Keyword search fails on paraphrase,\nPidgin and typing errors"),
             (290, "Office hours only; travel and queues\nfor simple questions"),
             (400, "36 needed facts unpublished;\nsome pages contradict each other"),
             (510, "Informal answers may be outdated\nand have no source")]
    for y, t in probs:
        s.rect(720, y, 350, 70, SOFT, ACCENT, 8, 1.2)
        s.text(895, y + 35, t, 12.5, 400, INK)
        s.line([(630, y + 35 if y < 400 else y + 41), (718, y + 35)], stroke=ACCENT, dash="4 4")
    s.text(895, 62, "Problems observed", 14, 700, ACCENT)
    s.save("fig_existing_system")


def existing_process():
    s = Svg(900, 1000, "Flowchart of the existing enquiry process")
    cx = 330
    def term(y, t):
        s.add(f'<rect x="{cx - 90}" y="{y}" width="180" height="44" rx="22" fill="{NEUTRAL}" stroke="{INK}" stroke-width="1.5"/>')
        s.text(cx, y + 22, t, 14, 700)
    term(55, "Start")
    s.line([(cx, 99), (cx, 120)])
    s.box(cx - 150, 122, 300, 50, "Student has a question")
    s.line([(cx, 172), (cx, 194)])
    s.box(cx - 170, 196, 340, 60, "Search the website and portals", sub="by keyword; must know which site")
    s.line([(cx, 256), (cx, 280)])
    s.diamond(cx, 325, 240, 90, "Answer found?")
    s.line([(cx + 120, 325), (700, 325), (700, 840)])
    s.label(540, 310, "yes")
    s.box(590, 842, 220, 60, "Read the page", sub="may be outdated or conflicting")
    s.line([(cx, 370), (cx, 396)])
    s.label(cx + 22, 383, "no", anchor="start")
    s.box(cx - 170, 398, 340, 60, "Ask friends or social media", sub="answer has no official source")
    s.line([(cx, 458), (cx, 482)])
    s.diamond(cx, 528, 260, 92, "Trustworthy\nanswer?")
    s.line([(cx + 130, 528), (520, 528), (520, 920), (cx + 92, 920)])
    s.label(470, 512, "yes")
    s.line([(cx, 574), (cx, 600)])
    s.label(cx + 22, 587, "no", anchor="start")
    s.box(cx - 170, 602, 340, 60, "Call, e-mail or travel to the office", sub="contacts not always published")
    s.line([(cx, 662), (cx, 686)])
    s.diamond(cx, 732, 260, 92, "Office open and\nreachable?")
    s.line([(cx - 130, 732), (60, 732), (60, 210), (cx - 172, 210)])
    s.label(80, 716, "no: try again later", anchor="start")
    s.line([(cx, 778), (cx, 804)])
    s.label(cx + 22, 791, "yes", anchor="start")
    s.box(cx - 170, 806, 340, 60, "Queue and get an answer from staff", sub="no record of the question is kept")
    s.line([(cx, 866), (cx, 896)])
    s.line([(700, 902), (700, 942), (cx + 92, 942)])
    term(898, "End")
    s.save("fig_existing_process")


def proposed_system():
    s = Svg(1110, 760, "Proposed system: components and their relationships")
    s.actor(70, 110, "Student")
    s.actor(70, 520, "Staff")
    s.box(170, 100, 230, 90, "Student chat interface", sub="ask, browse topics,\nsee sources and offices", fill=NEUTRAL)
    s.box(170, 510, 230, 90, "Staff console", sub="answers, review queue, logs,\nevaluation, offices", fill=NEUTRAL)
    s.line([(105, 140), (168, 140)], both=True)
    s.line([(105, 550), (168, 550)], both=True)
    s.rect(450, 70, 400, 560, WHITE, INK, 14)
    s.text(650, 92, "Application server (FastAPI)", 15, 700)
    s.box(475, 110, 350, 50, "Web API", sub=None, fill=NEUTRAL)
    s.rect(475, 180, 350, 300, SOFT, ACCENT, 12, 1.4)
    s.text(650, 200, "Chat engine", 14, 700, ACCENT)
    comps = [("Normaliser", "Pidgin/SMS lexicon, spelling"), ("Embedder", "all-MiniLM-L6-v2 (ONNX)"),
             ("Retriever", "hybrid score over wordings"), ("Guard and decision", "small talk, other institutions, 0.51"),
             ("Office router", "picks the office for fallback")]
    for i, (t, sub) in enumerate(comps):
        s.box(495, 215 + i * 52, 310, 44, t, sub=sub, size=13, sub_size=11)
    s.box(475, 500, 165, 60, "Auth module", sub="PBKDF2 passwords,\nsessions", size=13, sub_size=11)
    s.box(660, 500, 165, 60, "Evaluation module", sub="test set, metrics,\nbaselines", size=13, sub_size=11)
    s.box(475, 575, 350, 40, "Optional rewording (online only, off by default)", size=12, sub=None)
    s.line([(400, 145), (473, 135)], both=True)
    s.line([(400, 555), (473, 530)], both=True)
    s.line([(650, 160), (650, 178)], both=True)
    s.cylinder(900, 120, 180, 300, "SQLite database", sub="kb_entries, kb_variants,\noffices, chat_logs, admins,\nsessions, eval_runs, cache")
    s.line([(825, 330), (898, 300)], both=True)
    s.line([(825, 530), (898, 400)], both=True)
    s.box(900, 470, 180, 80, "Knowledge files", sub="knowledge_base.json,\noffices.json, lexicon.json", fill=NEUTRAL, size=13, sub_size=11)
    s.line([(990, 470), (990, 422)])
    s.label(1000, 446, "load", anchor="start")
    s.box(900, 580, 180, 70, "Language model", sub="model.onnx on disk", fill=NEUTRAL, size=13, sub_size=11)
    s.line([(898, 610), (830, 270)], dash="4 4")
    s.line([(285, 600), (285, 690), (1095, 690), (1095, 300), (1082, 300)], stroke=ACCENT, dash="6 5")
    s.label(640, 708, "Review queue loop: unanswered questions are logged, staff add answers, the index is rebuilt immediately", 12.5, fill=ACCENT)
    s.text(650, 742, "Everything runs on one computer; no internet connection is needed after installation.", 13, 400, INK2)
    s.save("fig_proposed_system")


# ------------------------------------------------------------------ chapter 4: input / output design
def form(name, title, fields, buttons, w=760, note=None):
    h = 110 + sum(f[2] if len(f) > 2 else 60 for f in fields) + 80 + (30 if note else 0)
    s = Svg(w, h, title)
    s.rect(30, 55, w - 60, h - 75, WHITE, LINE, 14, 1.4)
    y = 80
    for f in fields:
        lab, hint = f[0], f[1]
        fh = f[2] if len(f) > 2 else 60
        s.text(60, y + 10, lab, 13.5, 700, INK, "start")
        box_h = fh - 30
        s.rect(60, y + 22, w - 120, box_h, FIELD, LINE, 8, 1.2)
        s.text(74, y + 22 + box_h / 2, hint, 12.5, 400, "#9a9088", "start", italic=True)
        y += fh
    x = 60
    for i, b in enumerate(buttons):
        bw = 14 + len(b) * 8.2
        s.rect(x, y + 12, bw, 40, ACCENT if i == 0 else WHITE, ACCENT if i == 0 else LINE, 20, 1.4)
        s.text(x + bw / 2, y + 32, b, 13.5, 700, WHITE if i == 0 else INK)
        x += bw + 14
    if note:
        s.text(60, y + 78, note, 12, 400, INK2, "start")
    s.save(name)


def inputs():
    form("in_chat", "Input design 1: student question form",
         [("Question (1 to 500 characters)", "e.g. abeg how much be acceptance fee for medicine", 70)],
         ["Send", "Suggested question chips"],
         note="Enter sends; empty or over-long input is rejected; a suggested question can be tapped instead of typing.")
    form("in_login", "Input design 2: staff sign-in form",
         [("Username", "admin"), ("Password", "********")], ["Sign in"],
         note="Wrong details return \"Wrong username or password.\" Sessions last 12 hours.")
    form("in_answer", "Input design 3: answer (knowledge base entry) form",
         [("Topic", "select: Admission, School fees, Registration ..."), ("Main question", "How much is the EBSU acceptance fee?"),
          ("Other wordings (one per line)", "What is the acceptance fee? / How much do I pay to accept ...", 90),
          ("Answer", "The Admission Procedures page lists ...", 110), ("Source page address (URL)", "https://ebsu.edu.ng/admission-procedures/"),
          ("Source title and date", "Admission Procedures; 2022/2023 header"), ("Office", "select: Bursary Unit"),
          ("Status / Featured / Confidence / Checked on", "active | featured | high | 2026-10-09")],
         ["Save answer", "Cancel", "Delete"])
    form("in_office", "Input design 4: office contact form",
         [("Office name", "Bursary Unit"), ("E-mail", "Not known yet"), ("Phone", "Not known yet"),
          ("Location", "Not known yet"), ("Description", "School fees, payments and official Bursary receipts", 80)],
         ["Save office"])
    form("in_review", "Input design 5: review queue action",
         [("Unanswered question (read-only)", "\"wetin i need carry go documentation\" (asked 1 time)"),
          ("Closest existing answer (read-only)", "adm-028: What documents do I take ... (score 0.49)")],
         ["Add as a wording", "Write a new answer", "Dismiss"])


def card_output(name, title, rows, w=820):
    h = 90 + sum(r[2] for r in rows) + 20
    s = Svg(w, h, title)
    s.rect(30, 55, w - 60, h - 75, WHITE, LINE, 14, 1.4)
    y = 70
    for kind, text, rh in rows:
        if kind == "chip":
            s.rect(55, y + 6, 150, 28, SOFT, ACCENT, 14, 1)
            s.text(130, y + 20, text, 12.5, 700, ACCENT)
        elif kind == "head":
            s.text(55, y + rh / 2, text, 15, 700, INK, "start")
        elif kind == "text":
            s.text(55, y + rh / 2, text, 13, 400, INK, "start")
        elif kind == "panel":
            s.rect(55, y + 4, w - 110, rh - 10, "#f4eee8", "#f4eee8", 10, 1)
            s.text(72, y + rh / 2, text, 12.5, 400, INK, "start")
        elif kind == "buttons":
            x = 55
            for b in text.split("|"):
                bw = 16 + len(b) * 7.6
                s.rect(x, y + 6, bw, 30, WHITE, LINE, 15, 1)
                s.text(x + bw / 2, y + 21, b, 12, 400, INK)
                x += bw + 10
        y += rh
    s.save(name)


def outputs():
    card_output("out_answer", "Output design 1: answer card", [
        ("chip", "School fees", 42),
        ("text", "The Admission Procedures page lists a non-refundable acceptance fee of N50,050 for\nMedicine and Surgery, Law, Nursing Science and Medical Laboratory Science, and\nN30,050 for other courses ... check the amount on the invoice the portal generates.", 78),
        ("panel", "Source: Admission Procedures\nebsu.edu.ng/admission-procedures, undated page (2022/2023 header)", 62),
        ("head", "Related questions", 30),
        ("buttons", "How do I pay my EBSU acceptance fee?|How do I print my acceptance fee receipt?", 44),
        ("buttons", "Helpful|Not helpful|Copy|Why this answer?", 44)])
    card_output("out_fallback", "Output design 2: fallback (referral) card", [
        ("head", "I don't have that yet", 32),
        ("text", "I've passed your question to the EBSU team so an answer can be added.\nMeanwhile, the office below can help.", 52),
        ("panel", "Bursary Unit: School fees, payments and official Bursary receipts.\nContact details for this office are not in my records yet.", 62),
        ("panel", "EBSU general enquiries: registrar@ebsu.edu.ng  |  0806 408 7963\nEnugu - Abakaliki Rd, Abakaliki  |  ebsu.edu.ng/contact-us", 62),
        ("head", "These might help", 30),
        ("buttons", "How much is EBSU school fees?|Does EBSU have a hostel for international students?", 44)])
    card_output("out_why", "Output design 3: \"Why this answer?\" explanation", [
        ("head", "How I read your question", 30),
        ("panel", "please how much is acceptance fee for medicine   (abeg -> please, be -> is)", 46),
        ("head", "Closest stored questions", 30),
        ("text", "1. How much is the EBSU acceptance fee?          score 0.95  meaning 0.93  spelling 0.97\n2. How do I pay my EBSU acceptance fee?          score 0.71\n3. How do I print my acceptance fee receipt?     score 0.62", 72),
        ("text", "Score scale 0 ------------------------ 0.51 (answer line) ------------- 1.00", 34),
        ("text", "The score blends meaning (sentence embeddings) with spelling (character n-grams).", 30)])
    # report-style outputs as tables
    report("out_chatlog", "Output design 4: chat log report (staff)",
           ["Time", "Question", "Decision", "Matched answer", "Score", "Office"],
           [["10:02", "abeg how much be acceptance fee...", "Answered", "fee-001", "0.95", "Bursary"],
            ["10:03", "how much is hostel fee for 100 level", "Fell back", "-", "0.49", "Bursary"],
            ["10:04", "cut-off mark for Medicine at UNN?", "Fell back", "-", "0.67", "-"],
            ["10:05", "hw do i chk my admsn status", "Answered", "adm-010", "0.89", "Admissions"]],
           [90, 300, 110, 130, 70, 120], note="Filters: decision, date range, search text; rows can be opened for detail.")
    report("out_evaluation", "Output design 5: evaluation report (staff)",
           ["Measure", "Value", "Measure", "Value"],
           [["Knowledge base", "106 answers, 384 wordings", "Wrong answers", "16.5%"],
            ["Test questions", "282 (212 answerable, 70 OOS)", "Out-of-scope declined", "70.0%"],
            ["Top-1 accuracy", "82.5%", "Fallback rate", "19.5%"],
            ["Answered correctly", "80.7%", "Overall accuracy", "78.0%"]],
           [200, 230, 190, 120], note="Followed by charts: comparison with simpler approaches, accuracy by topic and style,\nthreshold sweep, and the confusion summary by topic; every chart has a table view.")


def report(name, title, head, rows, widths, note=None):
    w = sum(widths) + 80
    h = 80 + 40 * (len(rows) + 1) + (60 if note else 20)
    s = Svg(w, h, title)
    x0, y0 = 40, 60
    x = x0
    for c, cw in zip(head, widths):
        s.rect(x, y0, cw, 40, NEUTRAL, LINE, 0, 1)
        s.text(x + 8, y0 + 20, c, 13, 700, INK, "start")
        x += cw
    for r, row in enumerate(rows):
        x = x0
        for c, cw in zip(row, widths):
            s.rect(x, y0 + 40 * (r + 1), cw, 40, WHITE, LINE, 0, 1)
            s.text(x + 8, y0 + 40 * (r + 1) + 20, c, 12.5, 400, INK, "start")
            x += cw
    if note:
        s.text(x0, y0 + 40 * (len(rows) + 1) + 32, note, 12, 400, INK2, "start")
    s.save(name)


def menu():
    s = Svg(1100, 470, "Menu (navigation) structure of the system")
    s.box(450, 55, 200, 50, "EBSU Enquiry Bot", fill=SOFT)
    s.box(170, 150, 220, 50, "Student area", fill=NEUTRAL)
    s.box(710, 150, 220, 50, "Staff console (sign-in)", fill=NEUTRAL)
    s.line([(550, 105), (550, 125), (280, 125), (280, 148)])
    s.line([(550, 125), (820, 125), (820, 148)])
    stu = ["Ask a question (chat)", "Browse topics", "Offices & contacts", "How it works", "History (in browser)"]
    for i, t in enumerate(stu):
        y = 230 + i * 44
        s.box(110, y, 230, 36, t, size=13, weight=500)
        s.line([(80, 200 + 0), (80, y + 18), (108, y + 18)], arrow=True) if False else None
    s.line([(280, 200), (280, 215), (90, 215), (90, 230 + 4 * 44 + 18)], arrow=False)
    for i in range(5):
        s.line([(90, 230 + i * 44 + 18), (108, 230 + i * 44 + 18)])
    staff = ["Overview", "Knowledge base", "Needs review", "Chat log", "Evaluation", "Sources", "Settings"]
    for i, t in enumerate(staff):
        col, row = i % 2, i // 2
        x, y = 640 + col * 230, 230 + row * 50
        s.box(x, y, 210, 38, t, size=13, weight=500)
    s.line([(820, 200), (820, 222)], arrow=False)
    s.line([(640, 222), (1060, 222)], arrow=False)
    s.label(850, 440, "Staff pages require a valid session; students need no account.", 12.5)
    s.save("fig_menu_structure")


if __name__ == "__main__":
    conceptual(); methodology(); existing_system(); existing_process(); proposed_system(); inputs(); outputs(); menu()
