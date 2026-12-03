# CHAPTER FOUR: SYSTEM DESIGN AND IMPLEMENTATION

This chapter presents the design of the proposed system and its implementation. The design covers the overall architecture; the program (control) design, with the answering algorithm, its flowchart and the sequence of messages; the input design; the output design; the database design; the knowledge base design; and the menu design.

The implementation section then describes the tools used, how each module was built, and the screens of the finished system.

## 4.1 Design Objectives

The design was guided by the requirements in Section 3.4 and by six objectives:
1. Answers must come only from official, source-cited information.
2. Matching must tolerate paraphrase, Pidgin, SMS abbreviations and misspellings.
3. The system must refer the student to an office rather than guess.
4. Staff must be able to maintain the content without programming.
5. The interface must be usable on a laptop or phone with no training.
6. The whole system must run on one computer without internet access.

## 4.2 System Architecture

The system follows a three-tier architecture: presentation, application and data (Figure 4.1).

![Figure 4.1: System architecture](figures/fig_architecture.png){width=5.2in}

**Presentation tier.** The student chat and the staff console are web pages written with Next.js and TypeScript, and exported as static files. They run in any modern browser.

**Application tier.** A Python FastAPI server serves the pages and a JSON application programming interface (API). Its chat engine contains the normaliser; the embedder, which runs the all-MiniLM-L6-v2 model through ONNX Runtime; the retriever; the guard and decision logic; and the office router.

The server also contains the authentication and evaluation modules.

**Data tier.** An SQLite database holds the knowledge base, offices, chat logs, staff accounts, sessions, evaluation runs and an embedding cache. Version-controlled files hold the original knowledge base, offices and lexicon, and are loaded into the database at start-up.

An optional rewording service (OpenAI or Gemini) can be switched on when internet access is available. It only rewords stored answers, and a rewording is rejected if it adds any number, e-mail address or link that is not in the original.

## 4.3 Program Design

### 4.3.1 The answering algorithm

The core of the system is the algorithm that turns a student's question into a reply. Figure 4.2 is its flowchart, and the steps are described below.

![Figure 4.2: Flowchart of the answering algorithm](figures/fig_flowchart.png){width=3.6in}

{{between:**Step 1: Normalisation.**|The decision step in pseudocode:}}

The decision step in pseudocode is:

```text
function respond(question):
    q <- normalise(question)
    for each entry e:
        e.score <- max over wordings v of e of
                   0.6 * cos(embed(q), embed(v))
                 + 0.4 * cos(ngrams(q), ngrams(v))
    best <- entry with the highest score
    if is_small_talk(q):
        reply <- fixed friendly reply
    else if names_other_institution(q) and not mentions_EBSU(q):
        reply <- "I only cover EBSU"
    else if best.score >= 0.51:
        reply <- best.answer + best.source + related questions
    else:
        office <- route_office(q, best)
        reply  <- "I don't have that yet" + office contacts
        add question to the review queue
    log(question, q, decision, best, score, office, time taken)
    return reply
```

### 4.3.2 Sequence of operations

Figure 4.3 shows the messages exchanged between components when a student asks a question:
1. The chat page posts the question to the API.
2. The API calls the chat engine.
3. The chat engine normalises, embeds and scores the question.
4. The chat engine reads the answer, source and office from the database and inserts a chat log row.
5. The reply returns through the API to the page, which displays the answer card.

![Figure 4.3: Sequence diagram for answering a question](figures/fig_sequence.png){width=5.2in}

## 4.4 Input Design

Input design specifies the data the system accepts, the forms through which it is entered, and the checks applied to it. The system has five input forms: one for students and four for staff. Each is shown below as a layout design, followed by the specification of its fields. The forms as implemented appear in Section 4.10.

### 4.4.1 Input forms

Figure 4.4 shows the layout of four of the forms:
- **the student question form**, a single text box at the bottom of the chat screen, with suggested questions that can be tapped instead of typing;
- **the staff sign-in form**, required before any staff page is shown;
- **the office contact form**, which records the details shown to students in a referral. Unconfirmed fields are left empty, so the chatbot says that the details are not in its records rather than showing an unverified number;
- **the review queue action**, which shows each unanswered question with its closest existing answer, and lets staff add the question as another wording of that answer, write a new answer, or dismiss it.

![Figure 4.4: Input designs: student question, staff sign-in, office contact and review action forms](figures/comp_inputs_small.png){width=6in}

Figure 4.5 shows the answer (knowledge base entry) form, used to add a new answer or edit an existing one. Every answer must name its official source.

![Figure 4.5: Input design of the answer form](figures/in_answer.png){width=3.9in}

### 4.4.2 Input specification and validation

Table 4.1 specifies every input field, its type and the validation applied.

Table: Table 4.1: Input specification and validation

| Form | Fields | Validation |
|---|---|---|
| Student question | Question (text); rating (+1/-1) | Question required, 1 to 500 characters; rating must refer to an existing log entry |
| Staff sign-in | Username; password | Both required; password checked against a salted PBKDF2 hash |
| Change password | Current and new password (twice) | New password at least 8 characters, entered twice identically |
| Answer | ID, topic, main question, other wordings, answer, source URL/title/date, office, status, featured, confidence, checked on | ID unique; topic, question and answer required; source expected for active answers; draft answers never shown to students |
| Office | Name, e-mail, phone, location, description | Name required; unconfirmed contacts left empty |
| Review action | Selected questions; target answer | Must refer to open review items and an existing answer |

## 4.5 Output Design

Output design specifies what the system presents to its users and in what form. The student receives three kinds of output: the answer card, the fallback (referral) card and the "Why this answer?" explanation.

Staff receive reports: the chat log, the review queue, the overview dashboard, the evaluation report and the sources and missing-facts report.

### 4.5.1 Output layouts

Figure 4.6 shows the four main output layouts.
- **Answer card**, shown when the best score is at least 0.51. It contains the topic, the stored answer, the source page with its title and date, up to two related questions, and buttons to rate the answer, copy it, or see why it was chosen.
- **Fallback (referral) card**, shown when the best score is below 0.51. It states that the answer is not yet available, names the most relevant office with its contacts, and suggests related questions. A question naming another university gets a short reply that the chatbot covers only EBSU.
- **"Why this answer?" explanation.** It shows how the question was read after normalisation, the closest stored questions with their scores, and where the best score sits relative to the 0.51 answer line.
- **Chat log report** for staff. It lists each question with its time, decision, matched answer, score and suggested office, and can be filtered by decision, date and text.

![Figure 4.6: Output designs: answer card, fallback card, explanation and chat log report](figures/comp_outputs.png){width=6in}

The other staff outputs are the overview dashboard, the review queue, the evaluation report (Chapter Five) and the sources report.

## 4.6 Database Design

### 4.6.1 Choice of database

SQLite was chosen as the database management system, for four reasons: it needs no separate server; it stores the whole database in one file that is easy to back up; it supports transactions; and with write-ahead logging, a power cut does not corrupt the data.

The database has nine tables. Figure 4.7 is the entity relationship diagram, and Tables 4.2 to 4.5 specify the tables.

![Figure 4.7: Entity relationship diagram of the database](figures/fig_erd.png){width=5.4in}

### 4.6.2 Relationships

The tables are related as follows:
- An **office** is responsible for many **knowledge base entries** (one-to-many, through `kb_entries.office_id`).
- An **entry** has many alternative **wordings** (one-to-many, through `kb_variants.entry_id`). Deleting an entry deletes its wordings.
- An **entry** can be the matched answer of many **chat log** rows, and an **office** can be the referral of many chat log rows (both one-to-many).
- An **administrator** can have many sign-in **sessions** (one-to-many).
- The **evaluation runs**, **embedding cache** and **meta** tables stand alone.

The design is in third normal form: each wording is stored once, in `kb_variants`, rather than as repeated columns; and office details are stored once, in `offices`, and referenced by identifier.

### 4.6.3 Table specifications

Table: Table 4.2: offices table

| Field | Data type | Constraint | Description |
|---|---|---|---|
| id | TEXT | Primary key | Office identifier, e.g. bursary |
| name | TEXT | Not null | Office name shown to students |
| description | TEXT | | What the office handles |
| email | TEXT | | Confirmed e-mail address, if any |
| phone | TEXT | | Confirmed telephone number(s), if any |
| location | TEXT | | Physical location, if known |
| url | TEXT | | Official web page of the office |
| keywords | TEXT (JSON list) | Not null, default [] | Words that route a fallback to this office |
| source_url | TEXT | | Page the contacts were taken from |
| priority | INTEGER | Not null, default 100 | Order used when several offices match |
| updated_by | TEXT | | Staff member who last edited the office |

Table: Table 4.3: kb_entries table (knowledge base answers)

| Field | Data type | Constraint | Description |
|---|---|---|---|
| id | TEXT | Primary key | Entry identifier, e.g. adm-004 |
| topic | TEXT | Not null | One of eleven topics |
| question | TEXT | Not null | Main wording of the question |
| answer | TEXT | Not null | Answer shown to students |
| source_url | TEXT | | Official page the answer comes from |
| source_title | TEXT | | Title of that page |
| source_date | TEXT | | Date or session shown on the page |
| office_id | TEXT | Foreign key to offices.id | Office responsible for the information |
| status | TEXT | Not null, default active | active or draft |
| featured | INTEGER | Not null, default 0 | 1 if shown as a suggested question |
| confidence | TEXT | | high or medium (how the fact was collected) |
| checked_on | TEXT | | Date a person confirmed the live page |
| curator_note | TEXT | | Notes on conflicts or collection |
| created_at | TEXT | Not null | Date and time created |
| updated_at | TEXT | Not null | Date and time last changed |
| updated_by | TEXT | | Who last changed it (seed or a staff username) |

Table: Table 4.4: chat_logs table

| Field | Data type | Constraint | Description |
|---|---|---|---|
| id | INTEGER | Primary key, auto-increment | Log row identifier |
| session_id | TEXT | | Random identifier of the browser session (not a person) |
| created_at | TEXT | Not null, indexed | Date and time of the question |
| question | TEXT | Not null | Question as typed |
| normalized | TEXT | | Question after normalisation |
| decision | TEXT | Not null | answered, fallback or smalltalk |
| entry_id | TEXT | | Matched entry, if answered |
| score | REAL | | Best match score |
| office_id | TEXT | | Office suggested |
| latency_ms | REAL | | Time taken to answer, in milliseconds |
| feedback | INTEGER | | +1 helpful, -1 not helpful |
| review_status | TEXT | Indexed | open, resolved or dismissed |
| resolved_entry_id | TEXT | | Answer that resolved the review item |
| rephrased | INTEGER | Not null, default 0 | 1 if the optional online rewording was used |

Table: Table 4.5: Other tables (wordings, staff accounts, sessions, evaluation runs, cache and settings)

| Table | Field | Data type | Constraint | Description |
|---|---|---|---|---|
| kb_variants | id | INTEGER | Primary key, auto-increment | Wording identifier |
| kb_variants | entry_id | TEXT | Foreign key to kb_entries.id, cascade delete | Entry this wording belongs to |
| kb_variants | text | TEXT | Not null | Another way of asking the question |
| admins | id | INTEGER | Primary key, auto-increment | Staff account identifier |
| admins | username | TEXT | Not null, unique | Sign-in name |
| admins | password_hash, salt | TEXT | Not null | PBKDF2-SHA256 hash (200,000 iterations) and its random salt |
| admins | created_at | TEXT | Not null | Date the account was created |
| admin_sessions | token | TEXT | Primary key | Random session token, sent as an HttpOnly cookie |
| admin_sessions | admin_id | INTEGER | Foreign key to admins.id, cascade delete | Account signed in |
| admin_sessions | created_at, expires_at | TEXT | Not null | Sign-in time and expiry (12 hours later) |
| eval_runs | id | INTEGER | Primary key, auto-increment | Evaluation run identifier |
| eval_runs | created_at, split, kb_size | TEXT, TEXT, INTEGER | Not null | When it ran, which question set, how many answers |
| eval_runs | params, metrics | TEXT (JSON) | Not null | Settings used; all measures, by topic and style, and the errors |
| embedding_cache | text, vector | TEXT, BLOB | Primary key (text) | A stored wording and its 384-number sentence vector |
| meta | key, value | TEXT | Primary key (key) | Internal settings, e.g. kb_seed_hash |

## 4.7 Knowledge Base Design

Each knowledge base entry holds one main question, its alternative wordings, one answer, its source (address, title and date), the responsible office, a confidence level and a curator's note. Alternative wordings let one answer match many phrasings; for example, "How much is the EBSU Post-UTME form?" is also stored as "What is the price of the EBSU screening form?". The knowledge base has 106 entries with 384 wordings, drawn from 47 official pages (Table 4.6); fourteen are featured as suggested questions. The uneven spread reflects what the official pages publish: admission is well documented, while hostels and examinations are barely covered.

{{table:Table 3.3|Table 4.6: Knowledge base contents by topic}}

Nine offices are defined for referrals, each with routing keywords and only the contact details found on official pages; where none were found, as for the Bursary Unit, the chatbot says so rather than showing an unverified number. The lexicon of Pidgin and SMS forms has 70 phrases and 144 words, plus 37 protected words that spelling correction never changes.

## 4.8 Menu Design

Figure 4.8 shows the menu structure of the system.

**The student area** needs no account. It offers the chat, browse topics, offices and contacts and an explanation of how the chatbot works.

The student's recent questions are kept in the browser.

**The staff console** opens only after sign-in. It has seven pages: Overview, Knowledge base, Needs review, Chat log, Evaluation, Sources and Settings.

![Figure 4.8: Menu structure of the system](figures/fig_menu_structure.png){width=5.0in}

The interface follows four design rules: a light theme with a warm off-white background and one accent colour; plain words, such as "answer line" instead of "threshold"; the same layout on every page; and a layout that adapts to phone screens, where the side panels fold away.

## 4.9 System Implementation

### 4.9.1 Development environment and tools

Table: Table 4.7: Tools and libraries used

| Layer | Tool (version) | Purpose |
|---|---|---|
| Server language | Python 3.13 | Server, retrieval and evaluation code |
| Web framework | FastAPI 0.143 with Uvicorn 0.54 | JSON API; serves the web pages |
| Embedding runtime | ONNX Runtime 1.31 with Hugging Face Tokenizers 0.23 | Runs all-MiniLM-L6-v2 on the processor |
| Numerical computing | NumPy 2.5 | Vector similarity and scoring |
| Spelling correction | RapidFuzz 3.14 | Fast edit-distance search over the vocabulary |
| Database | SQLite 3.45 | Knowledge base, chat logs, accounts, evaluation runs |
| Web interface | Next.js 16.4, React 19.3, TypeScript 5 | Student chat and staff console, exported as static pages |
| Styling | Tailwind CSS 4 | Layout and design tokens |
| Icons and motion | Phosphor Icons 2, Motion 14 | One icon set; gentle animation that respects reduced-motion settings |
| Testing | pytest; Playwright with Chromium | Automated tests, screenshots, offline test |

Python was chosen for its mature numerical and embedding libraries, FastAPI for a fast typed API, ONNX Runtime to run all-MiniLM-L6-v2 without PyTorch (giving the same vectors as sentence-transformers, checked on every start), SQLite because it needs no server, and Next.js with TypeScript for a typed interface exported as plain files.

### 4.9.2 Implementation of the modules

Table 4.8 summarises how each module was implemented. Key listings are available in the project repository.

Table: Table 4.8: Implementation of the modules

| Module (file) | Implementation |
|---|---|
| Knowledge loader (`knowledge/*.json`) | Answers, offices and the Pidgin/SMS lexicon are kept as version-controlled files and loaded into SQLite at start-up; staff edits in the console are preserved |
| Normaliser (`normalizer.py`) | Cleans the text, applies phrase rules (longest first) then word rules, turns digits between words into words, and corrects unknown words against the knowledge base vocabulary with RapidFuzz; every change is reported for the explanation panel |
| Embedder (`embedder.py`) | Tokenises with the model's tokenizer, runs all-MiniLM-L6-v2 through ONNX Runtime in batches, mean-pools and normalises the vectors; vectors of stored wordings are cached in the database |
| Retriever (`retriever.py`) | Holds the 384 wording vectors and a character n-gram TF-IDF index; computes both similarities, blends them and keeps each entry's best wording, in a few milliseconds |
| Chat engine (`engine.py`) | Small talk, other-institution guard, 0.51 threshold, office routing and logging; groups review items with cosine similarity of at least 0.82 and rebuilds the index when staff add a wording |
| Web API (`main.py`) | Public endpoints for chat, feedback, questions, topics and offices; staff endpoints for answers, logs, review, evaluation, offices, import and export, protected by a session cookie; PBKDF2-SHA256 passwords with 200,000 iterations |
| Interfaces (Next.js) | Student pages (chat, topics, offices, how it works) and seven staff pages; recent questions are kept only in the student's browser |
| Installer (`run.py`) | One command creates the Python environment, verifies the model checksum and output, builds the pages, loads the knowledge base, runs the evaluation and starts the server; `--check` confirms offline readiness |



## 4.10 Screens of the Implemented System

Figures 4.9 and 4.10 show the main screens of the implemented system, which correspond to the designs in Sections 4.4 and 4.5.

![Figure 4.9: Student screens of the implemented system](figures/comp_student_screens.png){width=6in}

![Figure 4.10: Staff screens of the implemented system](figures/comp_staff_screens.png){width=6in}

<!-- renumber:
(Table 3.3) => (Table 4.6)
score(*q*, *v*) = α · cos(*E*(*q*), *E*(*v*)) + (1 − α) · cos(*C*(*q*), *C*(*v*)) (3.1) => ::: {custom-style="Equation"}\nscore(*q*, *v*) = α · cos(*E*(*q*), *E*(*v*)) + (1 − α) · cos(*C*(*q*), *C*(*v*))          (4.1)\n:::
-->
