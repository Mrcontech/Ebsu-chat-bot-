# CHAPTER THREE: SYSTEM ANALYSIS AND METHODOLOGY

This chapter presents the methodology used to carry out the study and a detailed analysis of the existing system through which Ebonyi State University students obtain information, followed by an analysis of the proposed system. For each system, the components, the relationships between them, the processing steps, and the advantages and disadvantages are described, with diagrams. The chapter ends with the requirements and models of the proposed system.

## 3.1 Research Methodology

### 3.1.1 Choice of methodology

A methodology is the set of steps and practices used to plan, build and evaluate a system. This study adopted the **iterative and incremental prototyping methodology**. Under this methodology:
- a working core of the system is built early;
- the system is then extended in short cycles;
- each cycle ends with a test that shows whether the change improved the system.

The methodology was chosen over the linear waterfall model for two reasons:
- **Matching quality could only be judged by experiment.** The quality of a chatbot's matching cannot be fully specified in advance. It is discovered by running the system on realistic questions and studying its errors, and each cycle of the prototyping methodology provides exactly that feedback.
- **Each cycle produced a working system** that could be demonstrated to the supervisor and corrected early.

Object-oriented ideas were used within the methodology: the system is organised into components with clear responsibilities (normaliser, embedder, retriever, chat engine, database), and use case and sequence diagrams are used to model it.

### 3.1.2 Phases of the methodology

Figure 3.1 shows the phases. The first five phases form a cycle that was repeated until the results on the development question set stopped improving.

![Figure 3.1: Iterative prototyping methodology used in the study](figures/fig_methodology.png){width=5.8in}

1. **Requirements.** The topics students ask about, the users of the system (students and staff) and the official information sources were identified.
2. **Quick design.** The architecture, the structure of the knowledge base and the screens were sketched.
3. **Build prototype.** The prototype was built in four parts:
   - the knowledge base of question-and-answer pairs;
   - the matching engine;
   - the student chat;
   - the staff console.
4. **Test on the development set.** The prototype was run on 142 development questions written in English, Pidgin, misspelt and SMS styles. Its errors were studied.
5. **Refine.** The lexicon of Pidgin and SMS forms, the alternative wordings, the answer threshold and the blend of meaning and spelling scores were adjusted. A rule for questions about other universities was also added. The cycle then repeated.
6. **Final evaluation.** When the design was frozen, the system was run once on a separate, held-out set of 282 test questions. The results are reported in Chapter Five.
7. **Deployment.** The system was packaged so that one command installs and starts it on a laptop, with no internet connection needed after installation.

### 3.1.3 Methods of data collection

**Document analysis.** The main source of data was the official EBSU website (ebsu.edu.ng) and its portals. Searches were restricted to official EBSU domains, and only facts stated on those pages were recorded. For each fact, the page address, the page title and the date or session shown on the page were recorded.

The live pages could not be opened from the development environment, so facts were read from search-engine excerpts of the official pages. Each answer was marked with a confidence level:
- **high** where the page's own wording was seen (60 answers);
- **medium** where only a search summary of the page was available (46 answers).

**Gap analysis.** Information that students commonly need but that was not found on any official page was recorded separately, as were conflicts between pages (Appendix C).

**Observation of existing channels.** The channels through which students currently obtain information were examined:
- the main website;
- the portals;
- the contacts published for each office.

This examination established the existing system described in Section 3.2.

**Question sets.** Two sets of questions were written to imitate students' enquiries in four writing styles:
- a development set of 142 questions, used for tuning;
- a test set of 282 questions, used once for the final evaluation.

They are described in Chapter Five.

**Questionnaire.** A student questionnaire based on the System Usability Scale was prepared for the user evaluation (Appendix D).

## 3.2 Analysis of the Existing System

### 3.2.1 Description of the existing system

The existing system is not a single computer program. It is the set of channels through which a prospective or current EBSU student finds out information about the university. Figure 3.2 shows the five channels and the problems observed in each.

![Figure 3.2: The existing system of student enquiry at EBSU](figures/fig_existing_system.png){width=6.2in}

**The EBSU main website.** The website, ebsu.edu.ng, publishes:
- news and notices, such as Post-UTME screening and cut-off mark announcements;
- pages about the university, its faculties and departments;
- admission procedures and office pages.

A student searches it with the site's keyword search or by browsing the menus.

**The separate online portals.** EBSU operates several portals, each with its own purpose (Ebonyi State University, n.d.-c):
- the EBSU Portal, for student login and admission status;
- the Registration Portal, for admission applications, the acceptance fee and admission letters;
- the Transcript Application Portal;
- an online services portal, for eTranscript, eRecords, eClearance and eBursary;
- the learning management system.

Notices relevant to students are sometimes posted on a portal rather than on the main website. For example, the notice to confirm course registration appears on the EBSU Portal.

**The university offices.** The Admission Unit, the Bursary, the Registry, the ICT Centre, the School of Postgraduate Studies and other offices answer enquiries in person during working hours.

**Telephone and e-mail.** Some offices publish an e-mail address or a telephone number, for example:
- general enquiries through the Registrar;
- ICT support for portal problems;
- Transcript Portal support;
- the School of Postgraduate Studies.

Others, such as the Bursary and the Admission Unit, had no contact details on the pages examined.

**Informal channels.** Many students ask friends, senior students and course-mates, or post questions in social media groups.

### 3.2.2 Components of the existing system and their relationships

Table 3.1 lists the components of the existing system, their roles and how they relate to each other.

Table: Table 3.1: Components of the existing system and their relationships

| Component | Role | Relationship with other components |
|---|---|---|
| Student (enquirer) | Has a question and must find the answer | Chooses a channel; often tries several in turn |
| EBSU main website | Publishes notices and pages | Links to the portals; does not hold every fact; keyword search only |
| Online portals | Carry out transactions and some notices | Separate from the website and from each other; a student must know which to use |
| University offices | Own each process and answer in person | Hold the authoritative information; not all publish contacts; open only in working hours |
| Telephone and e-mail | Remote access to offices | Depend on published contacts; replies are not recorded centrally |
| Informal channels | Peer answers | Pass on information from the other channels, often without source or date |

The key weakness in these relationships is that **no component connects the others**:
- the student is the only link between the website, the portals and the offices;
- there is no shared record of what students ask;
- nothing ensures that the answer a student receives is current and official.

### 3.2.3 Processing in the existing system

Figure 3.3 shows the steps a student typically follows to answer a question under the existing system.

![Figure 3.3: Flowchart of the existing enquiry process](figures/fig_existing_process.png){width=4.9in}

1. The student searches the website and the portals by keyword.
2. If the answer is found, the student reads the page. The page may be out of date, or may conflict with another page.
3. If not, the student asks friends or a social media group. The answer there has no official source.
4. If that answer cannot be trusted, the student calls, e-mails or travels to the office concerned.
5. If the office is closed or unreachable, the student must try again later.
6. Otherwise the student queues and gets an answer from a member of staff.

At no point is the question recorded, so the university cannot learn which questions are asked most, or which ones its published information fails to answer.

### 3.2.4 Advantages of the existing system

1. **Authority.** Answers given in person by the responsible office are authoritative, and staff can handle unusual or personal cases.
2. **Rich official content.** The website and portals already publish a large amount of official information, such as admission procedures, cut-off marks, faculties and portals. This information can be reused.
3. **Transactions.** The portals let students carry out transactions, such as paying fees, printing letters and applying for transcripts, which no information service can replace.
4. **Human judgement.** Office staff can interpret rules and handle exceptions.
5. **No new cost.** The channels already exist and need no new investment.

### 3.2.5 Disadvantages of the existing system

1. **Scattered information.** The answer to one question may be on the main website, on any of five portals, or only in an office. Students must know where to look.
2. **Unforgiving search.** Keyword search finds a page only when the student uses the page's words. It fails for:
   - paraphrases, such as "How many days do I have to accept the offer?";
   - Pidgin, such as "Wetin be cut off for mass comm?";
   - misspellings, such as "cut off mark for bankin and finanace".
3. **Gaps and conflicts.** 36 items that students commonly need could not be found on the official pages, including fee amounts and hostel arrangements. Some pages contradict each other, for example two different acceptance fee figures on the same page.
4. **Limited availability.** Offices are open only in working hours. A student far from Abakaliki must travel and queue to ask a simple question, at a cost in time and money.
5. **Unpublished contacts.** Several offices publish no telephone number or e-mail address, so remote enquiry is not always possible.
6. **Unreliable informal answers.** Answers from peers and social media may be outdated or wrong, and carry no source a student can check.
7. **No record of demand.** No record is kept of the questions asked. The university therefore cannot see which information is in demand or missing, and staff answer the same routine questions repeatedly.

## 3.3 Analysis of the Proposed System

### 3.3.1 Description of the proposed system

The proposed system is a web-based, AI-powered enquiry chatbot: the EBSU Enquiry Bot. It gives students one place to ask questions about the university in their own words, in English, Nigerian Pidgin or SMS shorthand, with or without spelling errors.

It answers from a curated knowledge base of official EBSU information:
- 106 question-and-answer pairs;
- 384 question wordings;
- 47 official pages.

Every answer shows the official page it came from. When the chatbot is not confident that it has the right answer, it does not guess. It says that it does not have the answer yet, gives the contact details of the most relevant office, and passes the question to staff for review.

A staff console lets authorised staff maintain the knowledge base, turn unanswered questions into new answers, read the chat log, update office contacts and evaluate the chatbot's accuracy. The whole system runs on one computer, without an internet connection after installation.

### 3.3.2 Components of the proposed system and their relationships

Figure 3.4 shows the components of the proposed system and how they relate. Table 3.2 describes each component.

![Figure 3.4: Components of the proposed system and their relationships](figures/fig_proposed_system.png){width=6.2in}

Table: Table 3.2: Components of the proposed system and their relationships

| Component | Role | Relationship with other components |
|---|---|---|
| Student chat interface | Lets a student ask questions, see answers with sources, browse topics and view office contacts | Sends each question to the web API and displays the reply |
| Staff console | Lets staff maintain answers, review unanswered questions, read logs, edit offices and run the evaluation | Uses the web API after sign-in through the authentication module |
| Web API (FastAPI) | Receives requests and returns replies in JSON | Calls the chat engine, the authentication module and the evaluation module; reads and writes the database |
| Normaliser | Rewrites Pidgin and SMS forms and corrects spelling | First stage of the chat engine; uses the lexicon and the knowledge base vocabulary |
| Embedder | Turns a sentence into a 384-number meaning vector with all-MiniLM-L6-v2 | Used by the retriever; loads the language model from disk |
| Retriever | Scores the question against every stored wording, blending meaning and spelling similarity | Uses the embedder and the n-gram index built from the database |
| Guard and decision | Detects small talk and questions about other institutions; applies the 0.51 answer threshold | Decides between an answer and a fallback |
| Office router | Chooses the office to suggest in a fallback | Reads office keywords and contacts from the database |
| Authentication module | Checks staff passwords and sessions | Protects all staff functions of the web API |
| Evaluation module | Runs the held-out test set and computes accuracy measures | Uses the retriever; stores results in the database |
| SQLite database | Stores answers, wordings, offices, chat logs, staff accounts, sessions, evaluation runs and an embedding cache | Shared by all server components |
| Knowledge files | Version-controlled source of answers, offices and the lexicon | Loaded into the database at start-up |
| Language model file | The all-MiniLM-L6-v2 model on disk | Loaded by the embedder; no internet needed |

The components work together in two loops:
- **The answering loop:** a student asks; the chat engine normalises, scores and decides; the reply is shown and the exchange is logged.
- **The improvement loop:** unanswered questions enter the review queue; staff turn them into answers or extra wordings; the retriever's index is rebuilt immediately.

The improvement loop is what lets the knowledge base grow from the questions students actually ask.

### 3.3.3 Processing in the proposed system

When a student types a question, the system:
1. normalises the question;
2. scores it against all stored wordings, using a blend of 0.6 times meaning similarity and 0.4 times spelling similarity;
3. checks for small talk and for questions about other institutions;
4. returns the stored answer with its source if the best score is at least 0.51, and otherwise returns a referral to the most relevant office;
5. logs the exchange, and queues the question for review if it was not answered.

The algorithm, its flowchart and the sequence of messages between components are designed in detail in Chapter Four.

### 3.3.4 Advantages of the proposed system

1. **One place to ask, at any time.** Students can ask any time of day without travelling, in their own words.
2. **Forgiving understanding.** Paraphrases, Pidgin, SMS abbreviations and misspellings are understood. On the test set, 78.0% of all questions were handled correctly, against 61.7% for keyword search.
3. **Accountable answers.** Every answer is official, written and checked by a person, and shows its source page and date, so a student can verify it. The chatbot cannot invent a fee or a deadline.
4. **Honest fallback.** When unsure, the chatbot says so and names the right office, instead of guessing.
5. **Visible demand.** The chat log and review queue show staff what students ask and which information is missing.
6. **Easy maintenance.** Staff update answers through a web console, with no programming and no retraining, and changes take effect immediately.
7. **Works offline and at low cost.** The system runs on one ordinary laptop with no internet connection and no recurring cloud costs. Student questions never leave the university's machine.
8. **Fast.** Replies take about 6 milliseconds.

### 3.3.5 Disadvantages of the proposed system

1. **Limited to its knowledge base.** The chatbot cannot answer what its knowledge base does not contain, such as the 36 unpublished facts, until staff add them.
2. **Similar entries can be confused.** Questions about closely related entries, such as cut-off marks for different courses, are sometimes answered with a neighbouring entry. On the test set, 16.5% of answerable questions received a wrong answer.
3. **Pidgin remains harder.** Accuracy on Pidgin questions (71.4%) is lower than on plain English (81.8%).
4. **Content must be maintained.** Answers that change each session, such as fees, dates and cut-off marks, must be updated by staff, or they become outdated.
5. **No personal records or transactions.** The chatbot does not look up an individual student's results or fees, or take payments. Students still need the portals for these.
6. **Single-machine deployment.** As built, it serves users of one computer. Campus-wide access requires hosting on the university network.

### 3.3.6 Comparison of the existing and proposed systems

Table: Table 3.3: Comparison of the existing and proposed systems

| Feature | Existing system | Proposed system |
|---|---|---|
| Where to ask | Website, five portals, offices, phone, peers | One chat interface |
| Availability | Office hours for staff answers | At any time |
| Language accepted | The page's exact keywords | English, Pidgin, SMS shorthand, misspellings |
| Source of answer | Official (offices, pages) or unofficial (peers) | Official pages only, cited with each answer |
| When the answer is unknown | Student keeps searching or travels | Referral to the right office; question queued for staff |
| Record of questions | None | Chat log and review queue |
| Updating information | Edit web pages | Edit answers in the staff console; live immediately |
| Cost to the student | Time, travel, phone credit | None beyond access to the computer |
| Internet required | For website and portals | No (after installation) |

## 3.4 Requirements of the Proposed System

### 3.4.1 Functional requirements

Functional requirements state what the system must do. Table 3.4 lists them by user.

{{table:Table 3.1|Table 3.4: Functional requirements}}

### 3.4.2 Non-functional requirements

Non-functional requirements state how well the system must perform its functions. They are listed in Table 3.5.

{{table:Table 3.2|Table 3.5: Non-functional requirements}}

### 3.4.3 Hardware and software requirements

Table 3.6 lists the hardware and software needed to run the system.

Table: Table 3.6: Hardware and software requirements

| Item | Requirement |
|---|---|
| Processor | Any 64-bit laptop or desktop processor (tested on a 4-core 2.8 GHz processor) |
| Memory (RAM) | 4 GB or more recommended; the server process uses about 235 MB |
| Disk space | About 1 GB for the first setup; about 330 MB to run |
| Operating system | Windows 10 or 11, macOS or Linux |
| Python | Version 3.10 or newer |
| Node.js | Version 20.9 or newer, only to build the web pages on the first run |
| Web browser | Any current browser (Chrome, Edge, Firefox, Safari) |
| Internet | Only for the first installation |

## 3.5 Modelling of the Proposed System

### 3.5.1 Use case diagram

Figure 3.5 shows the two actors of the proposed system and their use cases.

**Students** can:
- ask a question;
- pick a suggested question;
- browse questions by topic;
- open an answer's source;
- see office contacts;
- rate an answer;
- ask again from their history.

When no answer is found, "get an office referral" extends "ask a question".

**Administrators** can:
- sign in;
- add, edit and delete answers;
- review unanswered questions;
- view the chat log;
- run the evaluation;
- view sources and gaps;
- edit office contacts;
- import and export answers.

![Figure 3.5: Use case diagram of the proposed system](figures/fig_use_case.png){width=5.6in}

### 3.5.2 Context diagram

The context diagram (Figure 3.6) shows the proposed system as a single process and its three external entities:
- **the student**, who sends questions and receives answers or referrals;
- **the administrator**, who sends answers, office details and review decisions, and receives the chat log, unanswered questions and accuracy results;
- **the official EBSU pages**, from which facts were collected before deployment.

![Figure 3.6: Context diagram (level 0 data-flow diagram)](figures/fig_context_dfd.png){width=5.8in}

### 3.5.3 Level 1 data-flow diagram

Figure 3.7 breaks the system into its main processes:
- normalising the question;
- matching it against the knowledge base;
- deciding and replying;
- logging the exchange for review;
- maintaining the knowledge base;
- evaluating accuracy.

It also shows the data stores each process reads and writes.

![Figure 3.7: Level 1 data-flow diagram](figures/fig_level1_dfd.png){width=6.2in}
