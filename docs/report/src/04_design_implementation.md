# CHAPTER FOUR: SYSTEM DESIGN AND IMPLEMENTATION

This chapter presents the design of the proposed system and its implementation. The design covers:
- the overall architecture;
- the program (control) design, with the answering algorithm, its flowchart and the sequence of messages;
- the input design;
- the output design;
- the database design;
- the knowledge base design;
- the menu design.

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

![Figure 4.1: System architecture](figures/fig_architecture.png){width=6in}

**Presentation tier.** The student chat and the staff console are web pages written with Next.js and TypeScript, and exported as static files. They run in any modern browser.

**Application tier.** A Python FastAPI server serves the pages and a JSON application programming interface (API). Its chat engine contains:
- the normaliser;
- the embedder, which runs the all-MiniLM-L6-v2 model through ONNX Runtime;
- the retriever;
- the guard and decision logic;
- the office router.

The server also contains the authentication and evaluation modules.

**Data tier.** An SQLite database holds the knowledge base, offices, chat logs, staff accounts, sessions, evaluation runs and an embedding cache. Version-controlled files hold the original knowledge base, offices and lexicon, and are loaded into the database at start-up.

An optional rewording service (OpenAI or Gemini) can be switched on when internet access is available. It only rewords stored answers, and a rewording is rejected if it adds any number, e-mail address or link that is not in the original.

## 4.3 Program Design

### 4.3.1 The answering algorithm

The core of the system is the algorithm that turns a student's question into a reply. Figure 4.2 is its flowchart, and the steps are described below.

![Figure 4.2: Flowchart of the answering algorithm](figures/fig_flowchart.png){width=4.5in}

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

![Figure 4.3: Sequence diagram for answering a question](figures/fig_sequence.png){width=6in}

## 4.4 Input Design

Input design specifies the data the system accepts, the forms through which it is entered, and the checks applied to it. The system has five input forms: one for students and four for staff. Each is shown below as a layout design, followed by the specification of its fields. The forms as implemented appear in Section 4.10.

### 4.4.1 Student question form

The student question form (Figure 4.4) is a single text box at the bottom of the chat screen. A student can type a question, or tap one of the suggested questions shown when the chat opens.

![Figure 4.4: Input design of the student question form](figures/in_chat.png){width=5.4in}

### 4.4.2 Staff sign-in form

Staff sign in with a username and password (Figure 4.5) before any staff page is shown.

![Figure 4.5: Input design of the staff sign-in form](figures/in_login.png){width=5in}

### 4.4.3 Answer (knowledge base entry) form

The answer form (Figure 4.6) is used to add a new answer or edit an existing one. Every answer must name its official source.

![Figure 4.6: Input design of the answer form](figures/in_answer.png){width=5.2in}

### 4.4.4 Office contact form

The office contact form (Figure 4.7) records the details shown to students in a referral. Fields with no confirmed value are left empty, and the chatbot then says that the details are not in its records, rather than showing an unverified number.

![Figure 4.7: Input design of the office contact form](figures/in_office.png){width=5in}

### 4.4.5 Review queue action

For each unanswered question, the review queue (Figure 4.8) shows the closest existing answer and three actions:
- add the question as another wording of that answer;
- write a new answer;
- dismiss it.

![Figure 4.8: Input design of the review queue action](figures/in_review.png){width=5.2in}

### 4.4.6 Input specification and validation

Table 4.1 specifies every input field, its type and the validation applied.

Table: Table 4.1: Input specification and validation

| Form | Field | Type | Length / values | Validation |
|---|---|---|---|---|
| Student question | Question | Text | 1 to 500 characters | Required; trimmed; over-long or empty input rejected |
| Student question | Session ID | Text | Random, up to 64 characters | Generated by the browser; identifies no person |
| Student question | Rating | Number | +1 or -1 | Must refer to an existing chat log entry |
| Staff sign-in | Username | Text | 1 to 64 characters | Required; must match a staff account |
| Staff sign-in | Password | Text (hidden) | 1 to 128 characters | Required; checked against a salted PBKDF2 hash |
| Change password | New password | Text (hidden) | At least 8 characters | Must be entered twice identically |
| Answer | ID | Text | e.g. adm-004 | Unique; generated if empty |
| Answer | Topic | Choice | One of 11 topics | Required |
| Answer | Main question | Text | Required | Must not be empty |
| Answer | Other wordings | Text list | One per line | Optional; duplicates removed |
| Answer | Answer text | Text | Required | Must not be empty |
| Answer | Source URL, title, date | Text | URL and free text | Source URL expected for every active answer |
| Answer | Office | Choice | One of the defined offices | Optional |
| Answer | Status | Choice | active or draft | Draft answers are never shown to students |
| Answer | Featured | Yes/No | | Featured answers appear as suggested questions |
| Answer | Confidence | Choice | high or medium | Records how the fact was collected |
| Answer | Checked on | Date | YYYY-MM-DD | Date a person confirmed the live page |
| Office | Name | Text | Required | Must not be empty |
| Office | E-mail, phone, location, description | Text | Optional | Left empty when not confirmed |
| Review action | Selected questions, target answer | Identifiers | | Must refer to open review items and an existing answer |

## 4.5 Output Design

Output design specifies what the system presents to its users and in what form. The student receives three kinds of output:
- the answer card;
- the fallback (referral) card;
- the "Why this answer?" explanation.

Staff receive reports:
- the chat log;
- the review queue;
- the overview dashboard;
- the evaluation report;
- the sources and missing-facts report.

### 4.5.1 Answer card

When the best score is at least 0.51, the student sees an answer card (Figure 4.9). It contains:
- the topic;
- the stored answer;
- the source page with its title and date;
- up to two related questions;
- buttons to rate the answer, copy it, or see why it was chosen.

![Figure 4.9: Output design of the answer card](figures/out_answer.png){width=5.6in}

### 4.5.2 Fallback (referral) card

When the best score is below 0.51, the student sees a fallback card (Figure 4.10). It states that the answer is not yet available, names the most relevant office with its contacts, and suggests related questions. When a question names another university, a short card explains that the chatbot covers only EBSU.

![Figure 4.10: Output design of the fallback card](figures/out_fallback.png){width=5.6in}

### 4.5.3 "Why this answer?" explanation

The explanation panel (Figure 4.11) shows:
- how the chatbot read the question after normalisation;
- the closest stored questions with their scores;
- the position of the best score relative to the 0.51 answer line.

This makes every decision transparent.

![Figure 4.11: Output design of the "Why this answer?" explanation](figures/out_why.png){width=5.6in}

### 4.5.4 Staff reports

The chat log report (Figure 4.12) lists each question with its time, the decision (answered or fell back), the matched answer, the score and the office suggested. It can be filtered by decision, date and text.

![Figure 4.12: Output design of the chat log report](figures/out_chatlog.png){width=6in}

The evaluation report (Figure 4.13) presents the results of the held-out test:
- the knowledge base size;
- the test set;
- top-1 accuracy, answered-correctly rate, wrong-answer rate, out-of-scope rejection, fallback rate and overall accuracy.

These are followed by charts comparing simpler approaches, accuracy by topic and writing style, the threshold sweep and the confusion summary by topic.

![Figure 4.13: Output design of the evaluation report](figures/out_evaluation.png){width=6in}

The other staff outputs are:
- **the overview dashboard:** number of answers, questions asked, the share answered, items waiting for review, questions per day and the most asked topics;
- **the review queue:** unanswered and poorly rated questions grouped by similarity, each with the closest answer;
- **the sources report:** every official page used, with the information still missing.

### 4.5.5 Output specification

Table: Table 4.2: Output specification

| Output | User | Content | Trigger |
|---|---|---|---|
| Answer card | Student | Topic, answer, source (URL, title, date), related questions, rating buttons | Best score at least 0.51 |
| Fallback card | Student | "I don't have that yet", office name and contacts, related questions | Best score below 0.51 |
| Other-institution reply | Student | Statement that the chatbot covers EBSU only | Question names another institution |
| Small-talk reply | Student | Short greeting or thanks | Greeting, thanks or goodbye |
| Why this answer? | Student | Normalised question, closest matches and scores, answer line | Student opens the panel |
| Overview dashboard | Staff | Counts, answered share, review count, questions per day, top topics | Staff opens Overview |
| Chat log | Staff | Time, question, decision, matched answer, score, office | Staff opens Chat log |
| Review queue | Staff | Grouped unanswered questions with counts and closest answer | Staff opens Needs review |
| Evaluation report | Staff | Test-set measures, baseline comparison, topic and style results, confusion summary | Staff opens or re-runs Evaluation |
| Sources report | Staff | Official pages used; missing facts and conflicts | Staff opens Sources |
| Export file | Staff | Knowledge base as JSON or CSV | Staff chooses Export |

## 4.6 Database Design

### 4.6.1 Choice of database

SQLite was chosen as the database management system, for four reasons:
- it needs no separate server;
- it stores the whole database in one file that is easy to back up;
- it supports transactions;
- with write-ahead logging, a power cut does not corrupt the data.

The database has nine tables. Figure 4.14 is the entity relationship diagram, and Tables 4.3 to 4.10 specify each table.

![Figure 4.14: Entity relationship diagram of the database](figures/fig_erd.png){width=6in}

### 4.6.2 Relationships

The tables are related as follows:
- An **office** is responsible for many **knowledge base entries** (one-to-many, through `kb_entries.office_id`).
- An **entry** has many alternative **wordings** (one-to-many, through `kb_variants.entry_id`). Deleting an entry deletes its wordings.
- An **entry** can be the matched answer of many **chat log** rows, and an **office** can be the referral of many chat log rows (both one-to-many).
- An **administrator** can have many sign-in **sessions** (one-to-many).
- The **evaluation runs**, **embedding cache** and **meta** tables stand alone.

The design is in third normal form:
- each wording is stored once, in `kb_variants`, rather than as repeated columns;
- office details are stored once, in `offices`, and referenced by identifier.

### 4.6.3 Table specifications

Table: Table 4.3: offices table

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

Table: Table 4.4: kb_entries table (knowledge base answers)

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

Table: Table 4.5: kb_variants table (alternative wordings)

| Field | Data type | Constraint | Description |
|---|---|---|---|
| id | INTEGER | Primary key, auto-increment | Wording identifier |
| entry_id | TEXT | Foreign key to kb_entries.id, cascade delete | Entry this wording belongs to |
| text | TEXT | Not null | Another way of asking the question |

Table: Table 4.6: chat_logs table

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

Table: Table 4.7: admins table

| Field | Data type | Constraint | Description |
|---|---|---|---|
| id | INTEGER | Primary key, auto-increment | Staff account identifier |
| username | TEXT | Not null, unique | Sign-in name |
| password_hash | TEXT | Not null | PBKDF2-SHA256 hash (200,000 iterations) |
| salt | TEXT | Not null | Random salt for the hash |
| created_at | TEXT | Not null | Date the account was created |

Table: Table 4.8: admin_sessions table

| Field | Data type | Constraint | Description |
|---|---|---|---|
| token | TEXT | Primary key | Random session token, sent as an HttpOnly cookie |
| admin_id | INTEGER | Foreign key to admins.id, cascade delete | Account signed in |
| created_at | TEXT | Not null | Sign-in time |
| expires_at | TEXT | Not null | Expiry time (12 hours after sign-in) |

Table: Table 4.9: eval_runs table

| Field | Data type | Constraint | Description |
|---|---|---|---|
| id | INTEGER | Primary key, auto-increment | Evaluation run identifier |
| created_at | TEXT | Not null | Date and time of the run |
| split | TEXT | Not null | Question set used (test) |
| kb_size | INTEGER | Not null | Number of answers at the time |
| params | TEXT (JSON) | Not null | Blend weight and threshold used |
| metrics | TEXT (JSON) | Not null | All measures, by topic and style, and the errors |

Table: Table 4.10: embedding_cache and meta tables

| Table | Field | Data type | Constraint | Description |
|---|---|---|---|---|
| embedding_cache | text | TEXT | Primary key | A stored wording |
| embedding_cache | vector | BLOB | Not null | Its 384-number sentence vector, so it is not recomputed |
| meta | key | TEXT | Primary key | Setting name, e.g. kb_seed_hash |
| meta | value | TEXT | | Setting value |

## 4.7 Knowledge Base Design

{{between:## 3.9 Knowledge Base Design|Table 3.3: Knowledge base contents by topic}}

{{table:Table 3.3|Table 4.11: Knowledge base contents by topic}}

{{between:: Table 3.3: Knowledge base contents by topic|## 3.10 Interface Design}}

## 4.8 Menu Design

Figure 4.15 shows the menu structure of the system.

**The student area** needs no account. It offers:
- the chat;
- browse topics;
- offices and contacts;
- an explanation of how the chatbot works.

The student's recent questions are kept in the browser.

**The staff console** opens only after sign-in. It has seven pages:
- Overview;
- Knowledge base;
- Needs review;
- Chat log;
- Evaluation;
- Sources;
- Settings.

![Figure 4.15: Menu structure of the system](figures/fig_menu_structure.png){width=6in}

The interface follows four design rules:
- a light theme with a warm off-white background and one accent colour;
- plain words, such as "answer line" instead of "threshold";
- the same layout on every page;
- a layout that adapts to phone screens, where the side panels fold away.

## 4.9 System Implementation

### 4.9.1 Development environment and tools

Table: Table 4.12: Tools and libraries used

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

The tools were chosen for the following reasons:
- **Python** has mature libraries for embeddings and numerical scoring.
- **FastAPI** gives a fast, typed web API with little code.
- **ONNX Runtime** runs the all-MiniLM-L6-v2 model without installing PyTorch, which keeps the installation small. Its vectors are the same as those of the sentence-transformers library: the installer checks a reference sentence on every start and requires a cosine similarity above 0.99.
- **SQLite** needs no database server.
- **Next.js with TypeScript** gives a typed, component-based interface that is exported as plain files, so the laptop runs a single Python process.

{{between:## 4.4 Implementation of the Modules|## 4.5 System Testing}}

## 4.10 Screens of the Implemented System

The screens below were taken from the running system during a labelled demonstration session. Each one corresponds to an input or output design in Sections 4.4 and 4.5.

![Figure 4.16: Student chat home screen, with suggested questions](figures/shot_chat_home.png){width=6in}

![Figure 4.17: Answer to a Pidgin question, with its source page](figures/shot_answer_pidgin.png){width=6in}

![Figure 4.18: The "Why this answer?" panel](figures/shot_why.png){width=6in}

![Figure 4.19: Fallback for a question the knowledge base cannot answer](figures/shot_fallback.png){width=6in}

![Figure 4.20: Reply to a question about another university](figures/shot_other_inst.png){width=6in}

![Figure 4.21: Browse topics page](figures/shot_topics.png){width=6in}

![Figure 4.22: Offices and contacts page](figures/shot_offices.png){width=6in}

![Figure 4.23: Staff sign-in page](figures/shot_login.png){width=6in}

![Figure 4.24: Staff console overview](figures/shot_overview.png){width=6in}

![Figure 4.25: Knowledge base list](figures/shot_knowledge.png){width=6in}

![Figure 4.26: Answer editor](figures/shot_editor.png){width=6in}

![Figure 4.27: Needs review queue](figures/shot_review.png){width=6in}

![Figure 4.28: Chat log](figures/shot_logs.png){width=6in}

![Figure 4.29: Sources and missing facts page](figures/shot_sources.png){width=6in}

![Figure 4.30: Settings page with office contacts](figures/shot_settings.png){width=6in}

![Figure 4.31: Student chat on a phone](figures/shot_mobile.png){width=4.4in}

<!-- renumber:
### 4.4.1 Knowledge base and loading => ### 4.9.2 Knowledge base and loading
### 4.4.2 Normaliser => ### 4.9.3 Normaliser
### 4.4.3 Embedder => ### 4.9.4 Embedder
### 4.4.4 Retriever => ### 4.9.5 Retriever
### 4.4.5 Chat engine => ### 4.9.6 Chat engine
### 4.4.6 Application programming interface => ### 4.9.7 Application programming interface
### 4.4.7 Student interface and staff console => ### 4.9.8 Student interface and staff console
### 4.4.8 One-command installer => ### 4.9.9 One-command installer
Step 1 of the algorithm in Section 3.7.4 => Step 1 of the algorithm in Section 4.3.1
the chat (Figures 4.7 to 4.11) => the chat (Figures 4.16 to 4.20)
browse topics (Figure 4.12) => browse topics (Figure 4.21)
offices and contacts (Figure 4.13) => offices and contacts (Figure 4.22)
The staff console has seven pages (Figures 4.14 to 4.21) => The staff console has seven pages (Figures 4.23 to 4.30)
(Table 3.3) => (Table 4.11)
score(*q*, *v*) = α · cos(*E*(*q*), *E*(*v*)) + (1 − α) · cos(*C*(*q*), *C*(*v*)) (3.1) => ::: {custom-style="Equation"}\nscore(*q*, *v*) = α · cos(*E*(*q*), *E*(*v*)) + (1 − α) · cos(*C*(*q*), *C*(*v*))          (4.1)\n:::
-->
