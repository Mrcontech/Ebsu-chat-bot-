DESIGN AND IMPLEMENTATION OF A WEB-BASED AI-POWERED CHATBOT FOR STUDENT ENQUIRY SERVICES IN EBONYI STATE UNIVERSITY, ABAKALIKI

BY

**\[STUDENT'S FULL NAME\]**

**\[REGISTRATION NUMBER\]**

A PROJECT SUBMITTED TO THE DEPARTMENT OF COMPUTER SCIENCE, FACULTY OF SCIENCE, EBONYI STATE UNIVERSITY, ABAKALIKI, IN PARTIAL FULFILMENT OF THE REQUIREMENTS FOR THE AWARD OF THE DEGREE OF BACHELOR OF SCIENCE (B.Sc.) IN COMPUTER SCIENCE

\[MONTH, YEAR\]

CERTIFICATION

This is to certify that this project, titled "Design and Implementation of a Web-Based AI-Powered Chatbot for Student Enquiry Services in Ebonyi State University, Abakaliki", was carried out by **\[STUDENT'S FULL NAME\]** with registration number **\[REGISTRATION NUMBER\]** in the Department of Computer Science, Faculty of Science, Ebonyi State University, Abakaliki, and meets the requirements for the award of the Bachelor of Science (B.Sc.) degree in Computer Science.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**\[SUPERVISOR'S NAME\]**\
Supervisor\
Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**\[HEAD OF DEPARTMENT'S NAME\]**\
Head of Department\
Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**\[EXTERNAL EXAMINER'S NAME\]**\
External Examiner\
Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

DECLARATION

I, **\[STUDENT'S FULL NAME\]**, declare that this project was carried out by me under the supervision of **\[SUPERVISOR'S NAME\]**, and that all sources used are acknowledged in the references. **\[Adapt this declaration to your department's template and its policy on AI-assisted writing and coding, and disclose the tools you used where that policy requires it.\]**

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**\[STUDENT'S FULL NAME\]**\
Student\
Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

DEDICATION

**\[Write your dedication here.\]**

ACKNOWLEDGEMENTS

**\[Thank your supervisor, the Head of Department and lecturers of the Department of Computer Science, the students who took part in the evaluation survey, and your family and friends. Keep it to one page.\]**

ABSTRACT

Students of Ebonyi State University (EBSU), Abakaliki, look for information on admission, fees, registration, courses and other matters across a main website, several separate portals and offices whose contact details are not always published. This project designed and implemented a web-based chatbot that answers such enquiries from a curated knowledge base of 106 question-and-answer pairs (384 question wordings) taken from 47 official EBSU web pages, with every answer citing its source. The chatbot is retrieval-based rather than generative. A student's question is normalised for Nigerian Pidgin, SMS abbreviations and spelling errors, encoded with the all-MiniLM-L6-v2 sentence-embedding model and compared with every stored wording, using a weighted blend of embedding similarity and character n-gram similarity. The stored answer is returned only when the best score reaches a threshold chosen on a development set; otherwise the chatbot refers the student to the most relevant office and queues the question for staff. A staff console supports editing the knowledge base, turning unanswered questions into new answers, reading the chat log and re-running the evaluation. The system was built with Next.js (TypeScript), Python (FastAPI) and SQLite, and runs fully offline on one laptop.

On a held-out set of 282 student-style questions (212 answerable and 70 out of scope) written in plain English, Pidgin, misspelt and abbreviated forms, the best match was correct for 82.5% of answerable questions, and the correct answer was among the top three for 95.8%. With the threshold applied, 80.7% of answerable questions were answered correctly and 70.0% of out-of-scope questions were declined, for an overall accuracy of 78.0%, against 61.7% for a keyword search of the kind used on FAQ pages. The median response time was 5.8 milliseconds. The results show that a small, curated, source-cited knowledge base with a confidence threshold can give accurate and accountable enquiry support without internet access, and that the knowledge base can grow from the questions students actually ask.

**Keywords:** chatbot, information retrieval, sentence embeddings, student enquiry services, Nigerian Pidgin, Ebonyi State University

TABLE OF CONTENTS

Right-click here and choose Update Field to build the table of contents.

LIST OF TABLES

Table 2.1: Comparison of chatbot architectures

Table 2.2: Review of related university chatbots

Table 3.1: Functional requirements

Table 3.2: Non-functional requirements

Table 3.3: Knowledge base contents by topic

Table 3.4: Structure of the kb_entries table

Table 3.5: Structure of the chat_logs table

Table 3.6: Development and test question sets

Table 3.7: Evaluation measures

Table 4.1: Development and deployment environment

Table 4.2: Tools and libraries

Table 4.3: System test cases

Table 4.4: Results on the held-out test set

Table 4.5: Comparison with simpler approaches

Table 4.6: Accuracy by topic

Table 4.7: Accuracy by writing style

Table 4.8: Examples of errors on the test set

Table 4.9: System Usability Scale results (to be completed)

LIST OF FIGURES

Figure 3.1: System architecture

Figure 3.2: Use case diagram

Figure 3.3: Context diagram (level 0 data-flow diagram)

Figure 3.4: Level 1 data-flow diagram

Figure 3.5: Flowchart of the answering algorithm

Figure 3.6: Sequence diagram for answering a question

Figure 3.7: Entity relationship diagram

Figure 4.1: Headline results on the evaluation page

Figure 4.2: Overall accuracy of the full system and simpler approaches

Figure 4.3: Accuracy by topic

Figure 4.4: Accuracy by writing style

Figure 4.5: Effect of the answer threshold on the test set

Figure 4.6: Confusion summary by topic

Figure 4.7: Student chat home screen

Figure 4.8: Answer to a Pidgin question, with its source

Figure 4.9: The "Why this answer?" panel

Figure 4.10: Fallback for a question the knowledge base cannot answer

Figure 4.11: Reply to a question about another university

Figure 4.12: Browse topics page

Figure 4.13: Offices and contacts page

Figure 4.14: Staff sign-in page

Figure 4.15: Staff console overview

Figure 4.16: Knowledge base list

Figure 4.17: Answer editor

Figure 4.18: Needs review queue

Figure 4.19: Chat log

Figure 4.20: Sources and missing facts page

Figure 4.21: Settings page

Figure 4.22: Student chat on a phone

LIST OF ABBREVIATIONS

| **Abbreviation** | **Meaning**                                 |
|------------------|---------------------------------------------|
| AI               | Artificial Intelligence                     |
| AIML             | Artificial Intelligence Markup Language     |
| API              | Application Programming Interface           |
| CAPS             | Central Admissions Processing System (JAMB) |
| DFD              | Data-Flow Diagram                           |
| EBSU             | Ebonyi State University                     |
| ERD              | Entity Relationship Diagram                 |
| FAQ              | Frequently Asked Questions                  |
| JAMB             | Joint Admissions and Matriculation Board    |
| JSON             | JavaScript Object Notation                  |
| LLM              | Large Language Model                        |
| MRR              | Mean Reciprocal Rank                        |
| NLP              | Natural Language Processing                 |
| ONNX             | Open Neural Network Exchange                |
| OOS              | Out of scope                                |
| RAG              | Retrieval-Augmented Generation              |
| SMS              | Short Message Service                       |
| SQL              | Structured Query Language                   |
| SUS              | System Usability Scale                      |
| TF-IDF           | Term Frequency-Inverse Document Frequency   |
| UTME             | Unified Tertiary Matriculation Examination  |

# CHAPTER ONE INTRODUCTION

## 1.1 Background of the Study

Every academic session, a university receives the same questions from thousands of prospective and current students:

-   how much the screening form costs;
-   what the cut-off mark is for a course;
-   how to print an admission letter;
-   where to pay school fees;
-   how to apply for a transcript;
-   whom to contact when something goes wrong.

The answers usually exist somewhere: on a web page, in a notice, in a handbook or with a particular office. The difficulty for the student is finding the right answer, in time, without travelling to campus or waiting for an office to reply.

Ebonyi State University (EBSU), Abakaliki, has grown over four decades:

-   It began as the Abakaliki campus of the Anambra State University of Science and Technology (ASUTECH), established on 30 July 1980.
-   The campus passed to Enugu State University of Science and Technology (ESUT) in 1991.
-   After Ebonyi State was created in 1996, it became Ebonyi State University College in 1998.
-   It became a full university under the Ebonyi State University Law No. 7 of 1999 (Ebonyi State University, n.d.-a).

The university now lists ten faculties, from Science and Engineering to Law and Clinical Medicine (Ebonyi State University, n.d.-b). It publishes information for students on its main website and on several separate portals:

-   an EBSU portal for student login and admission status;
-   a registration portal for admission applications and acceptance fees;
-   a transcript application portal;
-   an online services portal;
-   a learning management system (Ebonyi State University, n.d.-c).

This information is valuable but spread out, and a student has to know which site or office holds which answer.

A chatbot is a computer program that converses with users in natural language (Adamopoulou & Moussiades, 2020a). The idea of judging a machine by its conversation goes back to Turing's (1950) imitation game. The first well-known chatbot, ELIZA, answered typed input with keyword-triggered rules kept apart from the program logic (Weizenbaum, 1966).

Since then, chatbots have moved from pattern matching to statistical and neural methods, and have been used widely in education:

-   Systematic reviews describe uses ranging from teaching assistance to administrative support (Okonkwo & Ade-Ibijola, 2021; Wollny et al., 2021).
-   The same reviews note that evaluation practice is still developing (Hwang & Chang, 2023).

Universities have built chatbots that answer frequently asked questions (Ranoliya et al., 2017), advise students on courses (Ho et al., 2018) and handle enquiries about administrative services (Hien et al., 2018).

Two developments make such a system practical for a Nigerian university today:

-   **Sentence-embedding models** turn a sentence into a vector so that sentences with similar meanings lie close together, even when they share few words (Reimers & Gurevych, 2019). Small models of this kind run quickly on an ordinary laptop, without a graphics card or an internet connection.
-   **Retrieval over a curated knowledge base** makes answers verifiable. The chatbot returns a stored answer that a person wrote and checked, together with the official page it came from, instead of generating new text that may be wrong.

Nigerian students also write in a particular way. A question about the acceptance fee may arrive as "How much is the acceptance fee?", "abeg how much be acceptance fee for medicine" (Nigerian Pidgin) or "hw much is acceptance fee 4 nursing" (SMS abbreviations), often with typing errors. A useful enquiry chatbot for EBSU must understand all of these.

## 1.2 Statement of the Problem

Students who need information about EBSU face several difficulties:

1.  **Information is scattered.** Answers are spread across the main website and at least five portals, each with its own purpose (Ebonyi State University, n.d.-c). Students who do not know where to look ask friends or social media groups, where answers may be out of date, or travel to campus to ask.
2.  **Some information is hard to find or inconsistent.** For this study, 36 items that students commonly ask about could not be found on the official pages. These include school fee amounts by faculty, hostel accommodation for ordinary students and the contact details of several offices (Appendix C). Some published information conflicts:
    -   the admission procedures page lists acceptance fees of N50,050 and N30,050 in one place and N30,000 in another;
    -   two official pages carry the same 2025/2026 cut-off title with different figures.
3.  **Keyword search is unforgiving.** A search box finds a page only when the student uses the same words as the page. It fails on paraphrases ("How many days do I have to accept the offer?"), Pidgin ("Wetin be cut off for mass comm?") and misspellings ("cut off mark for bankin and finanace").
4.  **General-purpose generative chatbots are not a safe substitute.** They need internet access, and a generated answer about a local fee or deadline may sound confident but be wrong, with no source the student can check.
5.  **Staff cannot see what students need.** When questions go to many offices by phone, email and in person, nobody has a record of which questions are asked most often or which ones the university's published information fails to answer.

No conversational enquiry service was found among the official EBSU pages consulted for this study. There is therefore a need for an enquiry system that is:

-   available at any time;
-   understands the way students actually write;
-   answers only from official information, with sources;
-   says honestly when it does not know and points the student to the right office;
-   can be maintained by university staff without programming;
-   works even where internet access is unreliable.

## 1.3 Aim and Objectives of the Study

The aim of this study is to design and implement a web-based, AI-powered chatbot that answers student enquiries about Ebonyi State University accurately, cites the official source of every answer, and works without internet access.

The specific objectives are:

1.  To build a curated knowledge base of question-and-answer pairs from official EBSU sources only, with every answer citing its source page. It covers admission, school fees, registration, courses and departments, hostels, examinations and results, transcripts, and contacts.
2.  To design a retrieval-based matching algorithm that tolerates paraphrase, Nigerian Pidgin, SMS abbreviations and misspellings, and that refers the student to the relevant office when it is not confident.
3.  To implement a web interface for students and a console for staff. Staff use the console to maintain the knowledge base, turn unanswered questions into answers and monitor usage.
4.  To evaluate the chatbot on a held-out set of student-style questions and compare it with simpler approaches. The evaluation measures top-1 accuracy, the fallback rate and the rejection of out-of-scope questions, and gives a confusion summary by topic.
5.  To package the system so that it installs with one command and runs fully offline on a single laptop.

## 1.4 Significance of the Study

**To students**, the chatbot offers answers at any time of day, in their own words, without a trip to campus. Every answer shows the official page it came from, so the student can confirm it. When the chatbot cannot answer, it names the office to contact instead of guessing.

**To university staff**, it reduces the number of routine enquiries that reach their offices. The chat log and the review queue also show which questions students ask and which ones the published information does not answer, so the university can improve its information where it matters most.

**To the university**, it shows that useful AI does not require recurring cloud costs or sending student questions to outside companies. The system runs on hardware the university already owns, its data stays on its own machine, and staff update it through a web console without programming.

**To researchers and students**, it provides a documented design and a repeatable evaluation method for retrieval-based chatbots in a multilingual, low-connectivity setting. The method uses separate development and test sets, compares the system with simpler approaches and measures out-of-scope rejection.

## 1.5 Scope of the Study

The study covers the design, implementation and evaluation of an enquiry chatbot for EBSU with two kinds of users:

-   students, both prospective and current;
-   staff administrators, who maintain the knowledge base.

The knowledge base covers eleven topics:

-   admission (Post-UTME screening, cut-off marks, direct entry, supplementary admission, acceptance and documentation);
-   school fees and payment;
-   portal registration;
-   faculties, departments and courses;
-   postgraduate studies;
-   examinations and results;
-   transcripts and certificates;
-   hostels;
-   student life;
-   contacts;
-   general information about the university.

The chatbot understands English questions, including Nigerian Pidgin expressions, SMS abbreviations and common misspellings.

The study does not cover:

-   personal student records (such as individual results or fee balances);
-   making payments;
-   signing in to the university's portals;
-   voice input;
-   languages other than English and Pidgin;
-   information about other institutions.

The system is deployed on a single computer and does not require the internet. An optional feature can reword answers with an online language model when a connection and an access key are available.

## 1.6 Limitations of the Study

1.  **Access to the live web pages.** The official pages could not be opened directly from the development environment. Facts were therefore collected from search-engine excerpts of those pages, and each answer records whether the page's own wording was seen (high confidence, 60 answers) or only a search summary (medium confidence, 46 answers). Every answer should be checked against the live page before the system is put into service; a checklist is provided for this.
2.  **Unpublished information.** Information the university does not publish online, such as fee amounts by faculty and hostel arrangements, could not be included. It is listed for the university to supply.
3.  **Test questions.** The development and test questions were written to imitate the way students phrase questions in English, Pidgin, misspellings and abbreviations. They were not collected from real students. The student survey in Chapter Four will add real users' views.
4.  **Time and resources.** The work was carried out by one student within one academic session.

## 1.7 Definition of Terms

**Chatbot:** A computer program that interacts with users through natural-language conversation.

**Knowledge base:** The collection of question-and-answer pairs from which the chatbot draws its answers. Each pair has alternative wordings of the question, an answer and its source.

**Retrieval-based chatbot:** A chatbot that answers by finding the most similar stored question and returning its stored answer, rather than generating new text.

**Sentence embedding:** A list of numbers (a vector) that represents the meaning of a sentence. Sentences with similar meanings have vectors that point in similar directions.

**Character n-gram:** A sequence of n consecutive characters within a word. For example, "fee" contains the 3-gram "fee" and is part of the 4-gram " fee" (with a space marking the word start). Matching on n-grams tolerates spelling mistakes.

**Cosine similarity:** A measure of how similar two vectors are, based on the angle between them. It ranges from -1 to 1, with 1 meaning they point in the same direction.

**Answer threshold (answer line):** The minimum matching score at which the chatbot gives a stored answer. Below it, the chatbot falls back.

**Fallback:** The chatbot's response when it is not confident. It says that it does not have the answer yet, gives the contact details of the most relevant office, and queues the question for staff review.

**Out-of-scope question:** A question that the knowledge base does not answer, such as a question about another university or about information EBSU has not published.

**Normalisation:** Rewriting a question before matching, for example changing "wetin" to "what" and correcting "admsn" to "admission".

**Nigerian Pidgin:** An English-based contact language widely spoken in Nigeria, for example "How I go check my admission?" for "How do I check my admission?".

**Top-1 accuracy:** The percentage of answerable questions for which the chatbot's best match is the correct knowledge-base entry.

**Development set and test set:** Two separate sets of questions with known correct answers. The development set is used to choose the system's settings. The test set is used once, at the end, to measure performance on questions the system was not tuned on.

## 1.8 Organisation of the Work

**Chapter Two** reviews the literature on chatbots, their architectures and their use in higher education, the retrieval and embedding methods used in this work, the handling of noisy and Pidgin text, and how chatbots are evaluated.

**Chapter Three** analyses the existing ways EBSU students obtain information. It then sets out the requirements and the design of the proposed system: architecture, data flow, algorithm, database and evaluation plan.

**Chapter Four** describes the implementation, the tests carried out and the evaluation results, with screenshots of the working system.

**Chapter Five** summarises the work, draws conclusions and makes recommendations for deployment and further work.

# CHAPTER TWO LITERATURE REVIEW

## 2.1 Introduction

This chapter reviews the literature on which the project is built:

-   the concepts behind conversational agents;
-   the main ways chatbots are built;
-   the use of chatbots in higher education and a review of related systems;
-   the retrieval and embedding techniques used in this work;
-   the problem of informal and Pidgin text;
-   the methods used to evaluate enquiry chatbots.

The chapter ends by identifying the gap that this project addresses.

## 2.2 Conceptual Review

### 2.2.1 Chatbots and conversational agents

A chatbot is a program that holds a conversation with a human user in natural language, by text or by voice (Adamopoulou & Moussiades, 2020a). Turing (1950) proposed judging whether a machine can think by whether its conversation can be told apart from a person's. Weizenbaum's (1966) ELIZA showed that simple keyword rules could produce surprisingly convincing dialogue. ELIZA also introduced a design principle that remains useful: keep the conversational content (its "script") separate from the program that uses it.

Chatbots are commonly divided by purpose:

-   open-domain chatbots, which converse about anything;
-   task-oriented or closed-domain chatbots, which help users complete a task or find information in one area.

A university enquiry chatbot is closed-domain. It succeeds when it gives a correct, current answer about the institution, or sends the user to someone who can.

### 2.2.2 Natural language processing

Natural language processing (NLP) is the branch of artificial intelligence concerned with getting computers to analyse and produce human language. An enquiry chatbot uses NLP to:

-   clean and normalise the user's text;
-   represent it in a form a computer can compare;
-   decide which stored question it most resembles.

It does not need full understanding of grammar or meaning. Robust matching of a question to a known question is enough.

### 2.2.3 Information retrieval and the vector space model

Information retrieval is the task of finding, in a large collection, the items relevant to a user's need (Manning et al., 2008). In the vector space model, each document and each query is a vector of term weights, and relevance is estimated by the cosine of the angle between the two vectors.

The most common weighting is TF-IDF:

-   A term's weight grows with its frequency in the document (term frequency, TF).
-   It shrinks with the number of documents that contain the term (inverse document frequency, IDF), so very common words count for little (Salton & Buckley, 1988; Manning et al., 2008).

BM25 extends this idea within a probabilistic framework and is a standard sparse-retrieval method (Robertson & Zaragoza, 2009). Word-level sparse methods share one weakness: two texts match only if they share words. A query with a misspelling or a paraphrase may share no word with the stored question that answers it.

### 2.2.4 Character n-grams

Representing text by its character n-grams addresses spelling variation. N-grams are short overlapping sequences of n characters, such as "adm", "dmi" and "mis" for "admission". A misspelt word such as "admision" still shares most of its n-grams with the correct spelling. Cavnar and Trenkle (1994) used n-gram profiles for robust text categorisation. Bojanowski et al. (2017) enriched word vectors with subword n-gram information, so that rare and misspelt words still receive useful representations. In this project, TF-IDF over character n-grams of 3 to 5 characters provides a "spelling" similarity between the student's question and each stored question.

### 2.2.5 Transformers and sentence embeddings

The Transformer architecture models a sentence by letting every word attend to every other word (Vaswani et al., 2017). BERT pre-trained a deep bidirectional Transformer on large text collections and set new standards on many language tasks (Devlin et al., 2018).

Comparing two sentences directly with BERT is slow. Sentence-BERT therefore fine-tuned BERT-style networks so that each sentence maps to a single vector, and similar sentences have a high cosine similarity (Reimers & Gurevych, 2019). This makes it possible to:

-   compute the vectors of all stored questions once;
-   compare a new question with all of them in milliseconds.

MiniLM compresses large Transformers into much smaller models with little loss in quality (Wang et al., 2020). The all-MiniLM-L6-v2 model used in this project is a six-layer sentence-embedding model of this family that produces 384-dimensional vectors. It is small enough to run on a laptop processor without a graphics card.

### 2.2.6 Out-of-scope questions and confidence thresholds

A closed-domain chatbot will be asked questions it was not built to answer. Larson et al. (2019) showed that task-oriented dialogue systems must recognise such out-of-scope queries, and built an evaluation dataset that includes them alongside 150 supported intents. A simple and widely used baseline is to threshold the system's confidence: if the best score is below a chosen value, treat the input as unknown (Hendrycks & Gimpel, 2017).

For a retrieval chatbot, the confidence is the similarity score of the best match. The threshold must be chosen on data separate from the final test, or the reported accuracy will be optimistic.

## 2.3 Theoretical Framework

### 2.3.1 The vector space model of retrieval

The matching component of this project rests on the vector space model described in Section 2.2.3. Questions are represented as vectors, and the answer to the stored question with the highest cosine similarity is retrieved. Two kinds of vectors are combined:

-   dense sentence embeddings, which capture meaning;
-   sparse character n-gram TF-IDF vectors, which capture spelling.

The theory's main assumption is that questions which are close in vector space ask for the same information. The evaluation in Chapter Four tests how far that assumption holds for EBSU questions.

### 2.3.2 Technology Acceptance Model

The Technology Acceptance Model holds that people's intention to use a system depends mainly on two perceptions (Davis, 1989):

-   its perceived usefulness;
-   its perceived ease of use.

The model guided two parts of this project:

-   **Design:** answers are short and cite their sources, and the interface needs no instructions.
-   **The student questionnaire** (Appendix D): it asks about usefulness and ease of use alongside the System Usability Scale (Brooke, 1996).

## 2.4 Chatbot Architectures

Adamopoulou and Moussiades (2020a) distinguish two broad approaches: pattern matching and machine learning. In practice, university chatbots fall into five families, compared in Table 2.1.

Table 2.1: Comparison of chatbot architectures

| **Approach**                        | **How it answers**                                                                        | **Strengths**                                                                  | **Weaknesses**                                                                                           | **Examples**                                                                                                |
|----------------------|-------------|-------------|------------|-------------|
| Rule-based (pattern matching, AIML) | Hand-written patterns trigger prepared replies                                            | Transparent; cheap; predictable                                                | Brittle: every phrasing, typo and Pidgin form must be anticipated                                        | ELIZA (Weizenbaum, 1966); ALICE-style bots (Abu Shawar & Atwell, 2007)                                      |
| Intent classification               | A trained classifier maps the message to one of a fixed set of intents, each with a reply | Handles paraphrase better than rules                                           | Needs labelled examples for every intent; retraining when content changes                                | FIT-EBot (Hien et al., 2018); EASElective (Ho et al., 2018); Rasa-style frameworks (Bocklisch et al., 2017) |
| Knowledge/ontology-based            | Questions are mapped onto a structured model of the domain                                | Structured, precise answers                                                    | The ontology is costly to build and maintain                                                             | Clarizia et al. (2018)                                                                                      |
| Retrieval-based                     | The question is compared with stored questions; the answer of the closest one is returned | Answers are curated and traceable; updating means editing data, not retraining | Cannot answer beyond the knowledge base; needs a threshold for fallback                                  | Ranoliya et al. (2017); this project                                                                        |
| Generative (LLM, RAG)               | A language model writes a new answer, possibly conditioned on retrieved documents         | Fluent; handles open-ended questions                                           | May state things its sources do not support; usually needs internet or costly hardware; harder to verify | Lewis et al. (2020)                                                                                         |

: Table 2.1: Comparison of chatbot architectures

Rule-based systems remain common in student projects because they are easy to build. However, the number of patterns grows quickly when users write informally. Intent classifiers learn from examples, but each new piece of information requires new labelled examples and retraining.

Generative models such as retrieval-augmented generation (Lewis et al., 2020) write fluent answers. However, for facts such as fees, cut-off marks and deadlines, a fluent answer that is wrong is worse than no answer. Retrieval of curated answers keeps every reply traceable to a person-checked source, at the cost of answering only what the knowledge base contains. That trade-off suits an official enquiry service, and it is the approach taken in this project.

## 2.5 Chatbots in Higher Education

Several systematic reviews have surveyed chatbots in education:

-   Okonkwo and Ade-Ibijola (2021) reviewed 53 articles and summarised the benefits of educational chatbots and the challenges facing them.
-   Wollny et al. (2021) screened 2,678 publications and analysed 74. They identified aligning evaluations with the objectives of each implementation as a key open challenge.
-   Hwang and Chang (2023) found that most studies used quantitative designs, but judged the field to be at an early stage.

Deployed examples show the range of uses:

-   Jill Watson, a virtual teaching assistant, answered routine questions for a large online course at Georgia Tech (Goel & Polepeddi, 2018).
-   LiSA was designed to give students information and services about university life (Dibitonto et al., 2018).
-   In West Africa, Essel et al. (2022) studied a chatbot teaching assistant in Ghanaian higher education.

The reviews agree that chatbots can give students quick access to information and reduce routine workload for staff, and that the quality of the content and of the evaluation decide whether they help.

## 2.6 Review of Related Works

Table 2.2 summarises university chatbots that are close to this project in purpose.

Table 2.2: Review of related university chatbots

| **Author(s) and year**    | **System and setting**                                       | **Approach**                                                                             | **Relevance to this study**                                                                                                                      |
|------------|--------------------|--------------------|----------------------|
| Ranoliya et al. (2017)    | Chatbot for university-related FAQs                          | AIML for greetings and general questions; Latent Semantic Analysis for service questions | Closest precedent: answers by similarity to a stored FAQ set. This project adds embeddings, Pidgin/SMS handling, sources and fallback evaluation |
| Ho et al. (2018)          | EASElective, advising students on elective courses           | Intent detection, conversation management, course-information management                 | Reports a perceived-usefulness study. Intent-based, so new content needs labelled examples                                                       |
| Hien et al. (2018)        | FIT-EBot, administrative and learning support                | Text classification and named-entity recognition                                         | Answers students on behalf of staff to reduce workload. Classifier-based                                                                         |
| Dibitonto et al. (2018)   | LiSA, campus assistant for university life                   | Design study, with a survey delivered by a chatbot                                       | Shows which information students want from a campus chatbot                                                                                      |
| Clarizia et al. (2018)    | Education support chatbot                                    | NLP with domain ontologies                                                               | Tested in an experimental campaign. Ontology maintenance is costly                                                                               |
| Goel and Polepeddi (2018) | Jill Watson, virtual teaching assistant for an online course | Answers routine student questions                                                        | Large-scale deployment, but course questions rather than institutional enquiries                                                                 |
| Essel et al. (2022)       | Chatbot teaching assistant, Ghanaian higher education        | Studied the chatbot's impact on students' learning                                       | West African evidence, but teaching rather than enquiries                                                                                        |

: Table 2.2: Review of related university chatbots

Three observations follow from the related works:

-   Most systems are built around intents, rules or ontologies that need specialist effort to extend.
-   The evaluations reported are usually user surveys rather than accuracy on held-out questions with a measured fallback behaviour.
-   None of the systems reviewed was designed for Nigerian students' mix of English, Pidgin and SMS abbreviations, or for operation without internet access.

## 2.7 Handling Nigerian Pidgin, Abbreviations and Misspellings

Nigerian Pidgin is widely used in everyday communication and online. NLP research on it has grown, including:

-   studies of code-switching in Nigerian online discussions (Ndubuisi-Obi et al., 2019);
-   unsupervised translation between West African Pidgin and English (Ogueji & Ahia, 2019);
-   sentiment resources for Nigerian Pidgin and Nigerian languages (Oyewusi et al., 2020; Muhammad et al., 2022).

These studies confirm that standard English models handle Pidgin poorly. Large Pidgin translation models are beyond the scope and hardware of an enquiry chatbot, however. A simpler and transparent approach is to normalise the most common Pidgin expressions and SMS abbreviations into standard English before matching:

-   "wetin" becomes "what";
-   "abeg" becomes "please";
-   "4" becomes "for" between words.

Remaining misspellings are corrected against the chatbot's own vocabulary, and character n-grams absorb what is left. The lexicon is a data file that staff can extend, in the same way as the knowledge base.

## 2.8 Evaluation of Enquiry Chatbots

The reviews in Section 2.5 note that chatbot evaluations are often weak or poorly aligned with the system's purpose (Wollny et al., 2021; Hwang & Chang, 2023). For an enquiry chatbot, an evaluation aligned with its objectives should measure four things:

1.  **Answer quality.** The share of answerable questions for which the best match is correct (top-1 accuracy), the share with the correct answer in the top three, and the mean reciprocal rank. These are standard retrieval measures (Manning et al., 2008). A confusion summary by topic shows which topics are mixed up.
2.  **Fallback behaviour.** How often answerable questions wrongly fall back, and how often out-of-scope questions are correctly declined (Larson et al., 2019). These two rates trade against each other through the threshold, so the threshold must be tuned on separate data.
3.  **Comparison with simpler baselines.** For example, keyword search, which is how an FAQ page with a search box behaves. This shows whether the more complex method is justified.
4.  **Usability and acceptance.** The System Usability Scale gives a score from 0 to 100 from ten standard statements (Brooke, 1996). Average scores have been benchmarked across many systems, which makes a single study's score interpretable (Bangor et al., 2008). Questions on usefulness and ease of use follow the Technology Acceptance Model (Davis, 1989).

Response time on the deployment hardware should also be reported. A further requirement is that test questions must not have been used to build or tune the system. Otherwise, the measured accuracy says little about new questions.

## 2.9 Summary of the Literature and the Research Gap

The literature shows that:

-   chatbots can usefully answer routine student questions;
-   retrieval over curated content is the most accountable way to answer factual institutional questions;
-   sentence embeddings make paraphrase matching practical on modest hardware;
-   out-of-scope questions must be handled explicitly;
-   evaluation is often the weakest part of educational chatbot studies.

In the literature reviewed, no system combines all of the following for a Nigerian university:

-   retrieval of source-cited answers from official information only;
-   robustness to Pidgin, SMS abbreviations and misspellings;
-   explicit, measured fallback to the right office;
-   maintenance by non-programming staff, including turning unanswered questions into new answers;
-   fully offline operation on a single laptop;
-   an evaluation on held-out questions that reports top-1 accuracy, fallback and out-of-scope rejection by topic and by writing style, compared with simpler baselines.

This project addresses that gap for Ebonyi State University.

# CHAPTER THREE SYSTEM ANALYSIS AND DESIGN

## 3.1 Introduction

This chapter covers:

-   the methodology followed;
-   an analysis of how students obtain information from EBSU today, and its problems;
-   the proposed system and its requirements;
-   the system's design: architecture, use cases, data flow, the answering algorithm, the database, the knowledge base and the user interface;
-   the plan for evaluating the system.

## 3.2 Research Methodology

### 3.2.1 Development methodology

The system was developed with an **iterative and incremental prototyping** methodology. A working core was built first and then extended in short cycles, each ending with a test against the development question set. The core was the matching engine, with a small knowledge base and a command-line test. The cycles were:

1.  **Knowledge collection.** Official EBSU pages were identified and their facts recorded as question-and-answer pairs, each with its source.
2.  **Matching engine.** Normalisation, sentence embeddings, character n-grams and the answer threshold were built and tuned on the development set.
3.  **Student interface.** The chat screen, suggested questions, answer cards with sources, and fallback cards with office contacts were added.
4.  **Staff console.** Sign-in, knowledge base editing, the review queue, the chat log, the evaluation page and office settings were added.
5.  **Packaging and evaluation.** A one-command installer and offline operation were added, and the final evaluation was run once on the held-out test set.

This methodology suited the project. The quality of the matching could only be judged by running it on realistic questions, and each cycle produced a system that could be demonstrated.

### 3.2.2 Data collection

The facts in the knowledge base were collected from the official EBSU website (ebsu.edu.ng) and its portals. Searches were restricted to official EBSU domains, and only facts stated on those pages were recorded. For each fact, the page address, the page title and the date or session shown on the page were recorded.

Because the live pages could not be opened from the development environment, facts were read from search-engine excerpts of the official pages. Each answer is marked with one of two confidence levels:

-   **high** when the page's own wording was seen (60 answers);
-   **medium** when only a search summary of the page was available (46 answers).

Information that students commonly need but that was not found on any official page was recorded separately as missing (Appendix C).

## 3.3 Analysis of the Existing System

At present, an EBSU student who needs information has four main channels:

1.  **The official website and portals.** The main website, ebsu.edu.ng, publishes news, notices (such as Post-UTME and cut-off mark announcements) and pages about faculties, admission procedures and offices. Separate portals serve particular purposes (Ebonyi State University, n.d.-c):
    -   the EBSU Portal for student login and admission status;
    -   the Registration Portal for admission applications, the acceptance fee and admission letters;
    -   the Transcript Application Portal;
    -   an online services portal for eTranscript, eRecords, eClearance and eBursary;
    -   the learning management system.
2.  **University offices.** The Admission Unit, the Bursary, the Registry, the ICT Centre, the School of Postgraduate Studies and other offices answer questions in person, by telephone or by email.
3.  **Published contacts.** Some offices publish an email address or telephone number: general enquiries through the Registrar, ICT support for portal problems, the Transcript Portal support line, and the School of Postgraduate Studies.
4.  **Informal channels.** Friends, senior students and social media groups.

## 3.4 Problems of the Existing System

1.  **Scattered information.** A single enquiry, such as "I have been admitted; what next?", may involve the main website, the Registration Portal, the EBSU Portal and an office. Students must know which one to use.
2.  **Gaps and inconsistencies.**
    -   36 items that students commonly ask about were not found on any official page (Appendix C). The most important are fee amounts by faculty, hostel arrangements for ordinary students and the contact details of the Bursary and the Admission Unit.
    -   Some published information conflicts. For example, the admission procedures page gives two different acceptance fee figures.
3.  **Keyword search.** Finding a page requires the student's words to match the page's words. This fails for paraphrases, Pidgin and misspellings.
4.  **Limited availability.** Offices are open only during working hours, and a student who lives far from Abakaliki pays to travel to ask a simple question.
5.  **No record of demand.** No single record shows which questions students ask most or which ones go unanswered, so the university cannot see where its information falls short.
6.  **Unreliable informal answers.** Answers from friends or social media may be out of date or wrong, with no source to check.

## 3.5 The Proposed System

The proposed system is a web-based enquiry chatbot that answers student questions from a curated knowledge base of official EBSU information. It addresses the problems above as follows:

-   **One place to ask.** Students type a question in their own words, in English, Pidgin or SMS shorthand, and get the stored answer with a link to the official page it came from. A "Browse topics" page lists every question the bot can answer.
-   **Honest fallback.** When the best match is below the answer threshold, the chatbot says it does not have the answer yet and gives the contact details of the most relevant office. It never invents an answer. The question is queued for staff.
-   **Forgiving matching.** Normalisation, sentence embeddings and character n-grams together handle paraphrase, Pidgin, abbreviations and typing errors.
-   **Visible demand.** Every question is logged without personal details. Staff see the most asked topics, the fallback rate and a review queue of unanswered questions, grouped by similarity.
-   **Easy maintenance.** Staff add and edit answers, add new wordings to existing answers and update office contacts through a web console, with no programming and no retraining.
-   **Works offline.** The whole system, including the language model, runs on one laptop without internet access. This suits a defence room, a help desk or an office with unreliable connectivity.

## 3.6 Requirements Specification

### 3.6.1 Functional requirements

Table 3.1: Functional requirements

| **No.** | **Requirement**                                                                                                                                    | **User** |
|-------|-------------------------------------------------------|----------|
| FR1     | Show suggested questions when the chat opens                                                                                                       | Student  |
| FR2     | Accept a typed question in English, Pidgin or SMS shorthand and return the best stored answer with its source page, title and date                 | Student  |
| FR3     | When no stored answer is good enough, show a fallback message with the most relevant office's contact details and related questions                | Student  |
| FR4     | Show why an answer was chosen: the closest stored questions, their scores and the answer threshold                                                 | Student  |
| FR5     | Let the student rate an answer as helpful or not helpful                                                                                           | Student  |
| FR6     | Let the student browse all answerable questions by topic and view office contacts                                                                  | Student  |
| FR7     | Keep the student's recent questions in their own browser, with an option to clear them                                                             | Student  |
| FR8     | Reply that the bot covers only EBSU when a question names another institution                                                                      | Student  |
| FR9     | Sign in and sign out securely; change the password                                                                                                 | Staff    |
| FR10    | Add, edit, deactivate and delete question-and-answer pairs, with alternative wordings, source, office, confidence and date checked                 | Staff    |
| FR11    | List unanswered and poorly rated questions, grouped by similarity, and turn them into new answers or extra wordings of existing answers            | Staff    |
| FR12    | View and filter the chat log                                                                                                                       | Staff    |
| FR13    | View the evaluation page: knowledge base size, held-out test set, top-1 accuracy, fallback rate, confusion summary by topic; re-run the evaluation | Staff    |
| FR14    | View the sources used and the list of missing facts; edit office contact details                                                                   | Staff    |
| FR15    | Import and export the knowledge base as JSON or CSV                                                                                                | Staff    |

: Table 3.1: Functional requirements

### 3.6.2 Non-functional requirements

Table 3.2: Non-functional requirements

| **No.** | **Requirement**                                                                                                                                   |
|--------|----------------------------------------------------------------|
| NFR1    | **Offline operation:** the system, including the language model and fonts, works with no internet connection                                      |
| NFR2    | **Accuracy and honesty:** every answer comes from an official source and cites it; below the threshold the system falls back instead of guessing  |
| NFR3    | **Performance:** a reply within one second on an ordinary laptop (the measured median is 5.8 ms; Chapter Four)                                    |
| NFR4    | **Ease of installation:** one command sets up and starts the system                                                                               |
| NFR5    | **Usability:** works on phones and laptops; plain language; no training needed                                                                    |
| NFR6    | **Maintainability:** content is changed through the console or data files, never by changing code                                                 |
| NFR7    | **Security:** staff passwords are stored as salted PBKDF2 hashes; staff pages require a session cookie; no personal data is stored about students |
| NFR8    | **Reliability:** data is kept in a single SQLite file with write-ahead logging, so a power cut does not corrupt it                                |

: Table 3.2: Non-functional requirements

## 3.7 System Design

### 3.7.1 System architecture

Figure 3.1 shows the architecture.

![Figure 3.1: System architecture](./media/rId57.png){width="5.763888888888889in" height="4.3805555555555555in"}

Figure 3.1: System architecture

The system has three layers on one computer:

-   **Presentation layer.** The student chat and the staff console are web pages written with Next.js (TypeScript) and exported as static files. They run in any modern browser on the laptop, and the layout adapts to phone-sized screens.
-   **Application layer.** A Python FastAPI server serves the pages and a JSON API. Its chat engine contains:
    -   the **normaliser**, which applies the Pidgin and SMS lexicon and corrects spelling;
    -   the **embedder**, which runs all-MiniLM-L6-v2 through ONNX Runtime;
    -   the **retriever**, which computes hybrid scores;
    -   the **guard**, which recognises other institutions;
    -   the **office router**, which picks the office for a fallback.
-   **Data layer.** An SQLite database holds the knowledge base, offices, chat logs, staff accounts, evaluation runs and an embedding cache. The knowledge base is also kept as version-controlled files (`knowledge_base.json`, `offices.json`, `lexicon.json`), from which the database is loaded.

An optional rewording service (OpenAI or Gemini) can be switched on when internet access is available. It only rewords stored answers. A rewording is rejected if it adds any number, email or link not in the original.

### 3.7.2 Use case diagram

Figure 3.2 shows the two actors and their use cases.

-   **Students** ask questions, pick suggested questions, browse topics, open sources, see office contacts, rate answers and ask again from their history.
-   **Getting an office referral** extends "ask a question" when no answer is found.
-   **Administrators** sign in, maintain answers, review unanswered questions, view the chat log, run the evaluation, view sources and gaps, edit office contacts, and import or export answers.

![Figure 3.2: Use case diagram](./media/rId61.png){width="5.6in" height="4.031999125109361in"}

Figure 3.2: Use case diagram

### 3.7.3 Data-flow diagrams

The context diagram (Figure 3.3) shows the system as a single process with three external entities:

-   the **student**, who sends questions and receives answers or referrals;
-   the **administrator**, who sends answers, office details and review decisions, and receives the chat log, unanswered questions and accuracy results;
-   the **official EBSU pages**, from which the curator collected facts before deployment.

![Figure 3.3: Context diagram (level 0 data-flow diagram)](./media/rId65.png){width="5.763888888888889in" height="2.8819444444444446in"}

Figure 3.3: Context diagram (level 0 data-flow diagram)

The level 1 diagram (Figure 3.4) breaks the system into its processes: normalise the question, score it against the knowledge base, decide and reply, log the exchange, maintain the knowledge base, and evaluate. It also shows the data stores they read and write.

![Figure 3.4: Level 1 data-flow diagram](./media/rId68.png){width="5.763888888888889in" height="4.483023840769904in"}

Figure 3.4: Level 1 data-flow diagram

### 3.7.4 The answering algorithm

Figure 3.5 shows the steps the chat engine follows for every question.

![Figure 3.5: Flowchart of the answering algorithm](./media/rId72.png){width="4.6in" height="6.266221566054243in"}

Figure 3.5: Flowchart of the answering algorithm

**Step 1: Normalisation.** The question is lower-cased and cleaned of punctuation. Then:

1.  Multi-word Pidgin and SMS phrases from the lexicon are replaced, longest first (for example, "wetin be" becomes "what is" and the greeting "how far" becomes "hello").
2.  Single words are mapped: "abeg" and "pls" become "please", "wetin" becomes "what", "admsn" becomes "admission".
3.  A digit between two words becomes a word ("4" becomes "for", "2" becomes "to"), except before units such as "level".
4.  Each remaining unknown word is corrected to the closest word in the knowledge base's own vocabulary, by edit distance. One edit is allowed for words of up to six letters and two edits for longer words. The first letter must match for short words. A list of protected words is never changed.

**Step 2: Scoring.** Every stored wording *v* of every entry is compared with the normalised question *q*:

score(*q*, *v*) = α · cos(*E*(*q*), *E*(*v*)) + (1 − α) · cos(*C*(*q*), *C*(*v*)) (3.1)

where:

-   *E*(·) is the 384-dimensional all-MiniLM-L6-v2 sentence embedding;
-   *C*(·) is the TF-IDF vector of character 3- to 5-grams, with sublinear term frequency;
-   α = 0.6 was chosen on the development set.

N-grams that never occur in the knowledge base still count towards the length of the question's vector. Questions full of unfamiliar words therefore score lower, which helps reject off-topic questions. An entry's score is the score of its best-matching wording.

**Step 3: Decision.** In order:

1.  If the question is small talk (a greeting or thanks), a fixed friendly reply is given.
2.  If it names another Nigerian institution and does not mention EBSU, the chatbot replies that it only covers EBSU.
3.  Otherwise, if the best entry's score is at least the threshold θ = 0.51, its stored answer is returned with its source and up to two related questions.
4.  If the score is below θ, the chatbot falls back. The office is chosen by keywords in the question; failing that, it is the office of the closest entry, if that entry scored at least 0.31; otherwise it is the general enquiries office. The question is added to the staff review queue.

**Step 4: Logging.** The question, its normalised form, the decision, the matched entry, the score, the office and the response time are stored in the chat log. No personal details are stored.

The decision step in pseudocode:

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

### 3.7.5 Sequence diagram

Figure 3.6 shows the messages exchanged when a student asks a question.

1.  The chat page posts the question to the API.
2.  The API calls the chat engine.
3.  The engine normalises, embeds and scores the question, reads the answer, source and office from the database, and inserts a chat log row.
4.  The reply returns to the page, which shows the answer card.

![Figure 3.6: Sequence diagram for answering a question](./media/rId76.png){width="5.763888888888889in" height="4.023846237970254in"}

Figure 3.6: Sequence diagram for answering a question

## 3.8 Database Design

Figure 3.7 shows the entity relationship diagram of the SQLite database. The relationships are:

-   An **office** is responsible for many **knowledge base entries**.
-   An entry has many alternative **wordings** (variants).
-   An entry can be the match for many **chat log** rows, and an office can be the referral for many chat log rows.
-   An **administrator** can have many sign-in **sessions**.
-   The **evaluation runs**, the **embedding cache** and the **meta** key-value table stand alone.

![Figure 3.7: Entity relationship diagram](./media/rId81.png){width="5.763888888888889in" height="4.29671697287839in"}

Figure 3.7: Entity relationship diagram

Tables 3.4 and 3.5 give the structure of the two central tables.

Table 3.4: Structure of the kb_entries table

| **Field**                             | **Type**           | **Description**                                          |
|-----------------------|--------------|-----------------------------------|
| id                                    | TEXT (primary key) | Entry identifier, e.g. adm-004                           |
| topic                                 | TEXT               | One of eleven topics, e.g. admission, fees               |
| question                              | TEXT               | The main wording of the question                         |
| answer                                | TEXT               | The answer shown to students                             |
| source_url, source_title, source_date | TEXT               | The official page the answer comes from                  |
| office_id                             | TEXT (foreign key) | The office responsible for this information              |
| status                                | TEXT               | active or draft                                          |
| featured                              | INTEGER            | 1 if shown among the suggested questions                 |
| confidence                            | TEXT               | high or medium (how the fact was collected)              |
| checked_on                            | TEXT               | Date a person confirmed the answer against the live page |
| curator_note                          | TEXT               | Notes on conflicts or collection                         |
| created_at, updated_at, updated_by    | TEXT               | Audit fields                                             |

: Table 3.4: Structure of the kb_entries table

Table 3.5: Structure of the chat_logs table

| **Field**                        | **Type**              | **Description**                                         |
|----------------------|---------------|-----------------------------------|
| id                               | INTEGER (primary key) | Log row identifier                                      |
| session_id                       | TEXT                  | Random identifier of the browser session (not a person) |
| created_at                       | TEXT                  | Date and time                                           |
| question, normalized             | TEXT                  | The question as typed and as normalised                 |
| decision                         | TEXT                  | answered, fallback or smalltalk                         |
| entry_id                         | TEXT                  | Matched entry, if answered                              |
| score                            | REAL                  | Best match score                                        |
| office_id                        | TEXT                  | Office suggested                                        |
| latency_ms                       | REAL                  | Time taken to answer                                    |
| feedback                         | INTEGER               | +1 helpful, -1 not helpful                              |
| review_status, resolved_entry_id | TEXT                  | Review queue state and the answer that resolved it      |

: Table 3.5: Structure of the chat_logs table

## 3.9 Knowledge Base Design

Each knowledge base entry holds:

-   one main question;
-   alternative wordings;
-   one answer;
-   its source (address, title and date);
-   the responsible office;
-   a confidence level and a curator's note.

Alternative wordings let one answer match many phrasings. For example, "How much is the EBSU Post-UTME form?" is also stored as "How much is the EBSU Post-UTME screening fee?" and "What is the price of the EBSU screening form?".

The knowledge base built for this project has 106 entries with 384 question wordings, drawn from 47 official pages (Table 3.3). Fourteen entries are featured as suggested questions.

Table 3.3: Knowledge base contents by topic

| **Topic**                    | **Entries** | **Question wordings** | **Official pages cited** |
|---------------------------|-------------|----------------|------------------|
| Admission                    | 30          | 130                   | 9                        |
| Courses and departments      | 24          | 78                    | 9                        |
| About EBSU                   | 11          | 32                    | 8                        |
| Student life                 | 10          | 32                    | 6                        |
| School fees                  | 7           | 25                    | 4                        |
| Registration                 | 6           | 24                    | 5                        |
| Contacts                     | 6           | 21                    | 5                        |
| Postgraduate                 | 5           | 18                    | 5                        |
| Exams and results            | 3           | 10                    | 3                        |
| Transcripts and certificates | 3           | 11                    | 3                        |
| Hostels                      | 1           | 3                     | 1                        |
| **Total**                    | **106**     | **384**               | **47** (distinct)        |

: Table 3.3: Knowledge base contents by topic

The uneven spread reflects what the official pages publish. Admission is well documented: Post-UTME notices, cut-off marks for each faculty, acceptance and documentation. Hostels and examinations are barely covered. This is why "Hostels" has a single entry and why hostel fees appear on the missing-facts list.

Nine offices are defined for referrals:

-   School of Postgraduate Studies;
-   Transcript Application Portal support;
-   Admissions support;
-   International Office;
-   University Library;
-   Health Services and Security;
-   ICT Support;
-   Bursary Unit;
-   general enquiries.

Each office has routing keywords and only the contact details found on official pages. Where none were found, as for the Bursary Unit, the chatbot says so rather than showing an unverified number.

The lexicon of Pidgin and SMS forms has 70 phrases and 144 single words, plus 37 protected words that the spelling corrector must not change.

## 3.10 Interface Design

The interface was designed in light mode with a warm off-white background and a burnt-orange accent, using plain words throughout:

-   "answer line" instead of "threshold";
-   "Why this answer?" instead of "similarity scores".

**The student chat** (Figure 4.7) has three panels on a laptop:

-   navigation on the left, with a *Works without internet* card;
-   the conversation in the middle, with a question box at the bottom;
-   the student's recent questions on the right.

On a phone, the side panels fold away.

Each answer appears as a card with:

-   a topic label;
-   the answer;
-   the source page;
-   related questions;
-   buttons to rate or copy the answer;
-   a "Why this answer?" panel.

A fallback appears as a card that names the best office and its contacts.

**The staff console** has a sidebar with seven pages: Overview, Knowledge base, Needs review, Chat log, Evaluation, Sources and Settings. Charts use one accent colour with grey for context, and every chart can be switched to a table view.

## 3.11 Evaluation Design

### 3.11.1 Question sets

Two sets of questions with known correct answers were prepared (Table 3.6). They were written to imitate how students phrase enquiries, in four styles:

-   plain English;
-   Nigerian Pidgin;
-   misspelt;
-   SMS-abbreviated.

The writers were shown each entry's main question and answer but not its stored alternative wordings. Each set also contains out-of-scope questions of two kinds:

-   off-topic ones, such as JAMB registration or the weather;
-   EBSU-related ones the knowledge base cannot answer, such as hostel fees or the convocation date.

Every one of the 106 entries is the correct answer for at least one test question.

Table 3.6: Development and test question sets

|                                    | **Development set**                                  | **Test set**                       |
|------------------------|----------------------------|---------------------|
| Questions                          | 142                                                  | 282                                |
| Answerable from the knowledge base | 106                                                  | 212                                |
| Out of scope                       | 36                                                   | 70                                 |
| Plain English                      | 50                                                   | 99                                 |
| Nigerian Pidgin                    | 36                                                   | 70                                 |
| Misspelt                           | 28                                                   | 57                                 |
| SMS-style abbreviations            | 28                                                   | 56                                 |
| Used for                           | Choosing the blend and the threshold; error analysis | Run once, for the reported results |

: Table 3.6: Development and test question sets

### 3.11.2 Measures

For each question, the system's best match and its score are recorded. Given the threshold, each question then falls into one of five outcomes:

-   answered correctly;
-   answered wrongly;
-   fell back although answerable;
-   out of scope and correctly declined;
-   out of scope but answered.

The measures in Table 3.7 follow from these counts.

Table 3.7: Evaluation measures

| **Measure**            | **Definition**                                                                                                          |
|--------------------|----------------------------------------------------|
| Top-1 accuracy         | Answerable questions whose best match is the correct entry, divided by all answerable questions (ignores the threshold) |
| Top-3 accuracy         | Answerable questions with the correct entry among the three best matches                                                |
| Mean reciprocal rank   | Average of 1 / (rank of the correct entry) over answerable questions                                                    |
| Answered correctly     | Answerable questions answered with the correct entry (best match correct and score at least the threshold)              |
| Wrong answers          | Answerable questions answered with a wrong entry                                                                        |
| In-scope fallback rate | Answerable questions that fell back                                                                                     |
| Out-of-scope declined  | Out-of-scope questions that fell back, divided by all out-of-scope questions                                            |
| Fallback rate          | All questions that fell back, divided by all questions                                                                  |
| Overall accuracy       | (Answered correctly + out-of-scope declined) divided by all questions                                                   |
| Confusion summary      | Count of questions by correct topic (rows) and the topic of the answer given, or fallback (columns)                     |

: Table 3.7: Evaluation measures

### 3.11.3 Tuning and comparison

The blend weight α was searched from 0 to 1 in steps of 0.1, and the threshold θ from 0.20 to 0.90 in steps of 0.01. For each α, the threshold that maximised overall accuracy on the development set was found. Ties went to the setting with fewer wrong answers, then to the higher threshold. The best pair was α = 0.6 and θ = 0.51.

Some entries share a fact; for example, the general cut-off mark appears in several cut-off entries. These pairs were declared in a file before the test set was run. A lenient accuracy that accepts them is reported separately, never in place of the strict one.

The test set was then run once on the final system and on five simpler systems. Each simpler system had its own threshold tuned on the development set in the same way:

1.  keyword search over whole words, as an FAQ page's search box does;
2.  character n-grams only;
3.  sentence embeddings only;
4.  the hybrid score without normalisation;
5.  the hybrid score with normalisation but without the other-institution guard.

### 3.11.4 User evaluation

A short questionnaire (Appendix D) will be given to students after they use the chatbot for set tasks. It contains:

-   the ten statements of the System Usability Scale;
-   task-specific statements on usefulness, trust and ease of use;
-   open questions.

The SUS score is computed with the standard formula (Brooke, 1996).

# CHAPTER FOUR IMPLEMENTATION AND RESULTS

## 4.1 Introduction

This chapter describes:

-   how the design in Chapter Three was implemented, and the tools used;
-   the tests carried out;
-   the results of the evaluation on the held-out test set, with an analysis of the errors;
-   screenshots of the working system;
-   the user evaluation, which is still to be carried out.

## 4.2 Development and Deployment Environment

Table 4.1: Development and deployment environment

| **Item**         | **Used for development and testing**       | **Needed to run the system**                                                       |
|--------------|------------------------|-----------------------------------|
| Operating system | Linux                                      | Windows 10 or 11, macOS or Linux                                                   |
| Processor        | 4-core Intel Xeon, 2.8 GHz                 | A 64-bit laptop processor                                                          |
| Memory           | 15 GB                                      | 4 GB recommended (the server process uses about 235 MB)                            |
| Disk space       |                                            | About 1 GB for the first setup; about 330 MB to run (Python environment and model) |
| Python           | 3.13                                       | 3.10 or newer                                                                      |
| Node.js          | 22                                         | 20.9 or newer, only to build the web pages on the first run                        |
| Web browser      | Chromium                                   | Any current browser                                                                |
| Internet         | Used to collect facts and install packages | Only for the first setup; not needed to run                                        |

: Table 4.1: Development and deployment environment

## 4.3 Choice of Tools

Table 4.2: Tools and libraries

| **Layer**           | **Tool (version)**                                  | **Purpose**                                                          |
|---------------|--------------------------|-------------------------------|
| Server language     | Python 3.13                                         | Server, retrieval and evaluation code                                |
| Web framework       | FastAPI 0.143 with Uvicorn 0.54                     | JSON API; serves the web pages                                       |
| Embedding runtime   | ONNX Runtime 1.31 with Hugging Face Tokenizers 0.23 | Runs all-MiniLM-L6-v2 on the processor                               |
| Numerical computing | NumPy 2.5                                           | Vector similarity and scoring                                        |
| Spelling correction | RapidFuzz 3.14                                      | Fast edit-distance search over the vocabulary                        |
| Database            | SQLite 3.45                                         | Knowledge base, chat logs, accounts, evaluation runs                 |
| Web interface       | Next.js 16.4, React 19.3, TypeScript 5              | Student chat and staff console, exported as static pages             |
| Styling             | Tailwind CSS 4                                      | Layout and design tokens                                             |
| Icons and motion    | Phosphor Icons 2, Motion 14                         | One icon set; gentle animation that respects reduced-motion settings |
| Fonts               | Outfit and JetBrains Mono, bundled                  | Text that looks the same offline                                     |
| Testing             | pytest; Playwright with Chromium                    | Automated tests, screenshots, offline test                           |

: Table 4.2: Tools and libraries

**Python** was chosen for the server because the machine-learning and numerical libraries needed for embeddings and scoring are mature in Python, and **FastAPI** gives a fast, typed web API with little code.

**ONNX Runtime** runs the all-MiniLM-L6-v2 model without installing PyTorch, which makes the installation much smaller. The vectors are the same as those produced by the sentence-transformers library: the installer checks a reference sentence on every start and requires a cosine similarity above 0.99.

**SQLite** needs no database server and keeps everything in one file.

**Next.js with TypeScript** gives a typed, component-based interface that is exported as plain files. This way the laptop runs a single Python process and needs no Node.js after the first build.

## 4.4 Implementation of the Modules

### 4.4.1 Knowledge base and loading

The knowledge base is written in `knowledge/knowledge_base.json`. Each entry holds:

-   an identifier and a topic;
-   the main question and its alternative wordings;
-   the answer;
-   the source (address, title and date);
-   the responsible office;
-   a confidence level, a "checked on" date and a curator's note.

Offices are kept in `knowledge/offices.json`, and the Pidgin and SMS lexicon in `knowledge/lexicon.json`. On start-up, the installer loads these files into the SQLite database. The files are reloaded only when they have changed and no staff edits in the database would be lost. Staff edits made in the console are kept.

### 4.4.2 Normaliser

The normaliser (`backend/app/normalizer.py`) implements Step 1 of the algorithm in Section 3.7.4:

1.  It cleans the text.
2.  It applies the phrase rules, longest first, and then the word rules.
3.  It turns digits between words into words.
4.  It corrects the remaining unknown words against the knowledge base's own vocabulary using RapidFuzz.

The vocabulary is rebuilt whenever answers change. Every change made is reported, so the "Why this answer?" panel can show, for example, that "admsn" was read as "admission".

### 4.4.3 Embedder

The embedder (`backend/app/embedder.py`):

1.  tokenises sentences with the model's own tokenizer;
2.  runs the ONNX model in batches;
3.  averages the token vectors (mean pooling) and scales the result to unit length.

The sentence vector of every stored wording is cached in the database, so restarting the server does not recompute them.

### 4.4.4 Retriever

The retriever (`backend/app/retriever.py`) holds a matrix of the 384 wording vectors and a sparse character n-gram TF-IDF index. For a question it computes:

-   the dense similarity with every wording, as one matrix product;
-   the n-gram similarity, by walking the index's posting lists.

It blends the two with weight α and takes each entry's best wording. With 384 wordings, ranking all 106 entries takes a few milliseconds.

### 4.4.5 Chat engine

The chat engine (`backend/app/engine.py`) implements the decision step:

-   small talk;
-   the other-institution guard;
-   the answer threshold;
-   office routing;
-   logging.

It also groups the review queue: unanswered questions whose sentence vectors have a cosine similarity of at least 0.82 are shown as one item with a count, so staff deal with each underlying need once.

When staff choose **Add as a wording**, the question is added to the chosen entry's wordings and the index is rebuilt immediately.

### 4.4.6 Application programming interface

The server (`backend/app/main.py`) offers a JSON API.

The public endpoints are:

-   `GET /api/meta`, `GET /api/questions`, `GET /api/topics/{topic}` and `GET /api/offices`;
-   `POST /api/chat` to ask a question;
-   `POST /api/feedback` to rate an answer.

The staff endpoints are under `/api/admin/`:

-   sign-in, sign-out and password change;
-   statistics;
-   answers (list, create, update, delete, try);
-   the chat log and the review queue;
-   the evaluation (view and run);
-   sources and offices;
-   import and export.

Every staff endpoint checks the session cookie. Passwords are stored as PBKDF2-SHA256 hashes with a random salt and 200,000 iterations. The same server also serves the exported web pages.

### 4.4.7 Student interface and staff console

The student pages are:

-   the chat (Figures 4.7 to 4.11);
-   browse topics (Figure 4.12);
-   offices and contacts (Figure 4.13);
-   an explanation of how the bot works.

The chat keeps the student's recent questions in the browser's own storage. Nothing about the student is sent to the server except the question and a random session identifier.

The staff console has seven pages (Figures 4.14 to 4.21). Its charts follow one rule throughout: one accent colour for the item that matters, grey for context, and a "Show table" button on every chart.

### 4.4.8 One-command installer

`run.py` sets up and starts everything with `python run.py`:

1.  It creates a Python virtual environment and installs the packages.
2.  It downloads the model, checks it against a published checksum and checks its output on a reference sentence.
3.  It builds the web pages if needed.
4.  It loads the knowledge base and runs the evaluation if none has been run.
5.  It starts the server and opens the browser.

`python run.py --check` confirms that everything needed to run offline is present. Key parts of the code are listed in Appendix A, and a user guide is given in Appendix E.

## 4.5 System Testing

### 4.5.1 Automated tests

Eighteen automated tests (pytest) run against a temporary database. All 18 pass.

Seven test the normaliser:

-   Pidgin phrases and words;
-   SMS abbreviations;
-   spelling correction against the bot's vocabulary;
-   no correction of unrelated words;
-   digits as words only between words;
-   "DE" read as direct entry;
-   reporting of changes.

Eleven test the API:

-   health check;
-   answers carry a source;
-   a Pidgin question is answered;
-   an off-topic question falls back with an office;
-   another institution is declined;
-   small talk;
-   feedback;
-   staff pages require sign-in;
-   an answer added by staff is then given to students;
-   an unanswered question is queued and can be resolved;
-   export and statistics.

### 4.5.2 Functional test cases

Table 4.3 lists the functional tests run on the finished system, with the actual results.

Table 4.3: System test cases

| **No.** | **Test**                                                         | **Input**                                                                                     | **Expected result**                          | **Actual result**                                                                                                                             | **Status** |
|------|--------------|-----------------|-------------|---------------|---------|
| 1       | Plain English question                                           | How much is the EBSU acceptance fee?                                                          | Acceptance fee answer with its source        | Answered (fee-001), score 1.00, source shown                                                                                                  | Pass       |
| 2       | Pidgin question                                                  | abeg how much be acceptance fee for medicine                                                  | Acceptance fee answer                        | Answered (fee-001), score 0.95                                                                                                                | Pass       |
| 3       | SMS shorthand and typos                                          | hw do i chk my admsn status                                                                   | Admission status answer                      | Answered (adm-010), score 0.89                                                                                                                | Pass       |
| 4       | Pidgin question                                                  | wetin be the post utme form price                                                             | Post-UTME form fee answer                    | Answered (adm-004), score 0.72                                                                                                                | Pass       |
| 5       | Question the knowledge base cannot answer                        | how much is hostel fee for 100 level students                                                 | Fallback naming the Bursary; question queued | Fallback (score 0.49) with Bursary Unit and general enquiries; queued for review                                                              | Pass       |
| 6       | Another institution                                              | What is the cut-off mark for Medicine at UNN?                                                 | "I only cover EBSU"; not queued              | Declined with the EBSU-only reply; not queued                                                                                                 | Pass       |
| 7       | Small talk                                                       | hello; thank you                                                                              | Friendly reply, no answer card               | Fixed greeting and thanks replies                                                                                                             | Pass       |
| 8       | Empty and over-long input                                        | empty text; 2,000 characters                                                                  | Rejected                                     | Rejected with an error (1 to 500 characters allowed)                                                                                          | Pass       |
| 9       | Wrong staff password                                             | admin with a wrong password                                                                   | Sign-in refused                              | Refused: "Wrong username or password."                                                                                                        | Pass       |
| 10      | Staff data without signing in                                    | Request for staff statistics                                                                  | Refused                                      | Refused: "Please sign in."                                                                                                                    | Pass       |
| 11      | Turning a review item into a wording (on a copy of the database) | wetin i need carry go documentation, then *Add as a wording of adm-028*                       | The same question is then answered           | Before: fallback, score 0.49. After: answered (adm-028), score 1.00. A new variant, "wetin i go carry go clearance", was also answered (0.53) | Pass       |
| 12      | Offline operation                                                | Every request to a host other than the laptop blocked; all 12 student and staff pages visited | Pages load and the bot answers               | 487 local requests, 0 to other hosts; question answered (fee-001)                                                                             | Pass       |

: Table 4.3: System test cases

## 4.6 Evaluation Results

### 4.6.1 Headline results

The final system was run once on the held-out test set of 282 questions, with the settings chosen on the development set (α = 0.6, θ = 0.51). Table 4.4 and Figure 4.1 give the results.

Table 4.4: Results on the held-out test set

| **Measure**                                                              | **Result**       | **Count**                                |
|-----------------------------------|-------------|-------------------------|
| Knowledge base size                                                      | 106 answers      | 384 question wordings, 47 official pages |
| Test questions                                                           | 282              | 212 answerable, 70 out of scope          |
| Top-1 accuracy (answerable questions)                                    | 82.5%            | 175 of 212                               |
| Top-3 accuracy                                                           | 95.8%            | 203 of 212                               |
| Mean reciprocal rank                                                     | 0.896            |                                          |
| Answered correctly                                                       | 80.7%            | 171 of 212                               |
| Wrong answers                                                            | 16.5%            | 35 of 212                                |
| Answerable questions that fell back                                      | 2.8%             | 6 of 212                                 |
| Out-of-scope questions declined                                          | 70.0%            | 49 of 70                                 |
| Fallback rate (all questions)                                            | 19.5%            | 55 of 282                                |
| **Overall accuracy**                                                     | **78.0%**        | **220 of 282**                           |
| Answered correctly, counting pre-declared overlapping entries as correct | 81.6%            | 173 of 212                               |
| Response time (mean, median, 95th percentile)                            | 6.0, 5.8, 7.9 ms |                                          |

: Table 4.4: Results on the held-out test set

![Figure 4.1: Headline results on the evaluation page](./media/rId108.png){width="5.763888888888889in" height="1.55625in"}

Figure 4.1: Headline results on the evaluation page

For 82.5% of answerable questions, the best match was the correct entry, and for 95.8% the correct entry was among the top three. This means that when the bot is wrong, the right answer is usually close by. That is why every answer card shows related questions.

With the threshold applied, 80.7% of answerable questions were answered correctly and only 2.8% fell back unnecessarily. At the same time, 70.0% of the out-of-scope questions were declined.

### 4.6.2 Comparison with simpler approaches

Table 4.5 and Figure 4.2 compare the full system with five simpler approaches. Each was run on the same test set, with its own threshold chosen on the development set.

Table 4.5: Comparison with simpler approaches (test set)

| **Approach**                                | **Top-1** | **Answered correctly** | **Wrong answers** | **Out of scope declined** | **Overall accuracy** |
|-------------------|--------|-----------|---------------|-----------|-----------|
| Keyword search (FAQ-page style)             | 71.2%     | 63.7%                  | 18.9%             | 55.7%                     | 61.7%                |
| Character n-grams only                      | 77.8%     | 74.5%                  | 18.4%             | 62.9%                     | 71.6%                |
| Sentence embeddings only                    | 82.1%     | 81.1%                  | 17.9%             | 51.4%                     | 73.8%                |
| Embeddings + n-grams, no normalisation      | 80.7%     | 75.0%                  | 13.7%             | 70.0%                     | 73.8%                |
| Embeddings + n-grams + normalisation        | 82.5%     | 80.7%                  | 16.5%             | 61.4%                     | 75.9%                |
| **Full system (+ other-institution guard)** | **82.5%** | **80.7%**              | **16.5%**         | **70.0%**                 | **78.0%**            |

: Table 4.5: Comparison with simpler approaches (test set)

![Figure 4.2: Overall accuracy of the full system and simpler approaches](./media/rId112.png){width="5.7in" height="2.8373326771653544in"}

Figure 4.2: Overall accuracy of the full system and simpler approaches

The comparison supports each design decision:

-   **Keyword search**, the way a search box on an FAQ page works, handled only 61.7% of questions correctly. The full system handled 78.0%: 16.3 percentage points more, or 46 more questions out of 282. This is the measured answer to how the chatbot differs from an FAQ page.
-   **Meaning and spelling complement each other.**
    -   Sentence embeddings alone found the right entry as often as the hybrid (82.1% top-1), but declined only 51.4% of out-of-scope questions. Meaning-based scores are high even for unrelated questions that use similar words.
    -   Character n-grams alone were better at declining but worse at matching.
    -   The blend, with normalisation, kept the matching of embeddings while declining more out-of-scope questions.
-   **Normalisation** raised the share of answerable questions answered correctly from 75.0% to 80.7%. It also made the system more willing to answer out-of-scope questions: 61.4% were declined, against 70.0% without normalisation. This is because cleaned-up text matches stored questions more strongly.
-   **The other-institution guard** recovered that loss: with it, 70.0% were declined and overall accuracy rose from 75.9% to 78.0%.

### 4.6.3 Results by topic

Table 4.6: Accuracy by topic (answerable test questions)

| **Topic**                    | **Correct** | **Questions** | **Accuracy** |
|------------------------------|-------------|---------------|--------------|
| Exams and results            | 6           | 6             | 100%         |
| School fees                  | 14          | 14            | 100%         |
| Postgraduate                 | 10          | 10            | 100%         |
| Registration                 | 12          | 12            | 100%         |
| Transcripts and certificates | 6           | 6             | 100%         |
| Student life                 | 17          | 20            | 85.0%        |
| Courses and departments      | 38          | 48            | 79.2%        |
| About EBSU                   | 17          | 22            | 77.3%        |
| Contacts                     | 9           | 12            | 75.0%        |
| Admission                    | 41          | 60            | 68.3%        |
| Hostels                      | 1           | 2             | 50.0%        |

: Table 4.6: Accuracy by topic (answerable test questions)

![Figure 4.3: Accuracy by topic](./media/rId116.png){width="5.3in" height="3.9926662292213475in"}

Figure 4.3: Accuracy by topic

Five topics were answered perfectly. Admission, the largest topic, was the hardest, at 68.3%.

The confusion summary (Figure 4.6) shows why. Most admission errors are confusions between neighbouring admission entries, not with other topics. Eleven of the 19 admission errors involve the family of cut-off mark entries, which differ only in the course or the session they cover:

-   the general cut-off;
-   Medicine;
-   Nursing and Medical Laboratory Science;
-   Law;
-   Accountancy and management;
-   Mass Communication and social sciences;
-   Education and Agriculture;
-   the previous session.

Across all topics, 26 of the 35 wrong answers came from a neighbouring entry in the same topic. Hostels has only two answerable questions, so its 50% says little.

![Figure 4.6: Confusion summary by topic](./media/rId119.png){width="5.7in" height="4.416411854768154in"}

Figure 4.6: Confusion summary by topic

### 4.6.4 Results by writing style

Table 4.7: Accuracy by writing style (all test questions)

| **Style**         | **Correct** | **Questions** | **Accuracy** |
|-------------------|-------------|---------------|--------------|
| SMS abbreviations | 46          | 56            | 82.1%        |
| Plain English     | 81          | 99            | 81.8%        |
| Misspelt          | 43          | 57            | 75.4%        |
| Nigerian Pidgin   | 50          | 70            | 71.4%        |

: Table 4.7: Accuracy by writing style (all test questions)

![Figure 4.4: Accuracy by writing style](./media/rId123.png){width="5.0in" height="1.9777766841644795in"}

Figure 4.4: Accuracy by writing style

SMS-abbreviated questions were handled as well as plain English, which shows that the lexicon covers common abbreviations well. Misspelt questions lost about six points.

Pidgin was the hardest style, at 71.4%. Pidgin sentences often differ from English in structure, not just in individual words. For example, "Dem don admit me for EBSU o! Wetin be the next step?" has few words in common with "I have been admitted. What should I do next?". The sentence-embedding model was trained mainly on standard English. Adding Pidgin wordings to the knowledge base, which staff can do from the review queue, is the most direct way to improve this.

### 4.6.5 Choice of the answer threshold

Figure 4.5 shows what happens on the test set as the threshold moves. Raising it:

-   declines more out-of-scope questions;
-   gives fewer wrong answers;
-   but sends more answerable questions to an office.

For example:

-   at a threshold of 0.40, overall accuracy is 73.8%, with 47.1% of out-of-scope questions declined;
-   at 0.60, it is 73.8% again, but 33.0% of all questions fall back;
-   at 0.70, wrong answers fall to 4.2%, but only 49.1% of answerable questions are answered correctly.

![Figure 4.5: Effect of the answer threshold on the test set](./media/rId127.png){width="5.7in" height="3.546666666666667in"}

Figure 4.5: Effect of the answer threshold on the test set

The threshold of 0.51 was chosen on the development set, where it gave 87.3% overall accuracy. On the test set it gave 78.0%. The best threshold on the test set, found afterwards for comparison, was 0.50, which gives 78.4%. The development choice was therefore within half a percentage point of the best possible. The drop from 87.3% on the development set to 78.0% on the test set is the reason the test set was kept apart: results on tuning data are optimistic.

### 4.6.6 Error analysis

Table 4.8 gives typical errors from the test set.

Table 4.8: Examples of errors on the test set

| **Question (style)**                                                                           | **Correct answer**                                      | **What the bot did**                                  | **Cause**                                                                               |
|-------------------|------------------|-------------------|-----------------|
| Wetin be cut off for mass comm for EBSU? (Pidgin)                                              | Cut-off mark for Mass Communication and social sciences | Gave the general cut-off mark (score 0.62)            | Neighbouring entries share most words; this pair was declared as overlapping in advance |
| EBSU offered me admission on CAPS. How many days do I have before the offer expires? (English) | How long do I have to accept my admission on JAMB CAPS? | Gave "How do I check my admission status?" (0.65)     | Paraphrase with few shared words                                                        |
| I don pay acceptance fee, where I go print my admission letter? (Pidgin)                       | How do I print my admission letter?                     | Gave "How do I pay my acceptance fee?" (0.71)         | Two topics in one question; the first one dominated                                     |
| Dem don admit me for EBSU o! Wetin be the next step? (Pidgin)                                  | I have been admitted. What should I do next?            | Fell back (0.44)                                      | Pidgin sentence structure                                                               |
| How much is hostel accommodation for 100 level students at EBSU? (out of scope)                | Not in the knowledge base                               | Gave the international students' hostel answer (0.70) | Missing fact with a closely related entry                                               |
| Who is the Chancellor of Ebonyi State University? (out of scope)                               | Not in the knowledge base                               | Gave the Vice-Chancellor answer (0.82)                | One word apart from a stored question                                                   |
| When EBSU convocation go hold this year? (out of scope)                                        | Not in the knowledge base                               | Gave the last matriculation ceremony (0.52)           | Related ceremony; just above the threshold                                              |
| How do I register for JAMB UTME 2027? (out of scope)                                           | Not in the knowledge base                               | Gave how to apply for the Post-UTME (0.61)            | JAMB question close to an EBSU admission entry                                          |

: Table 4.8: Examples of errors on the test set

The errors fall into three groups:

1.  **Neighbouring entries.** 26 of the 35 wrong answers were confusions within the same topic, mostly among the cut-off mark entries. Merging closely related entries into one answer would remove most of these. For example, a single cut-off mark answer could list every course.
2.  **Out-of-scope questions close to a stored entry.** 21 out-of-scope questions were answered. Examples are hostel questions answered with the international hostel entry, and campus-facility questions answered with the campuses entry. Most concern information the university has not published (Appendix C). Adding that information turns these errors into correct answers.
3.  **Pidgin structure.** Six answerable questions fell back, with scores between 0.42 and 0.51; four of them were in Pidgin. Adding Pidgin wordings from the review queue addresses this.

The same pattern appears outside the test set. "How do I register my courses?" is answered with the library registration entry, because the knowledge base has no answer on course registration. The most effective improvement is therefore to fill the missing facts, not to change the algorithm.

### 4.6.7 Response time

Response times were measured inside the chat engine, without caching, over the whole test set:

-   mean 6.0 ms;
-   median 5.8 ms;
-   95th percentile 7.9 ms.

This includes normalisation, embedding the question, scoring all 384 wordings and making the decision. Including the browser and network, answers appear instantly to the user.

### 4.6.8 Threats to validity

-   **Who wrote the questions.** The development and test questions were written to imitate students, not collected from students. Real questions may be longer, mix several requests or use expressions not covered. The chat log of a real deployment will show this.
-   **Overlaps.** One test question ("Can I study Computer Science Education at EBSU?") coincides with a stored wording. Two out-of-scope questions appear in both the development and test sets. These three questions are 1.1% of the test set and do not change the conclusions.
-   **Facts not checked against the live pages.** The facts were collected from search-engine excerpts. The evaluation measures whether the bot finds the right entry, not whether each entry is still current. Each entry must be checked against its live page (Section 5.3).

## 4.7 Screenshots of the System

The screenshots below were taken from the running system during a labelled demonstration session.

![Figure 4.7: Student chat home screen, with suggested questions](./media/rId135.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.7: Student chat home screen, with suggested questions

![Figure 4.8: Answer to a Pidgin question, with its source page](./media/rId138.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.8: Answer to a Pidgin question, with its source page

![Figure 4.9: The "Why this answer?" panel, showing the closest matches, their scores and the answer line](./media/rId141.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.9: The "Why this answer?" panel, showing the closest matches, their scores and the answer line

![Figure 4.10: Fallback for a question the knowledge base cannot answer, naming the office to contact](./media/rId144.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.10: Fallback for a question the knowledge base cannot answer, naming the office to contact

![Figure 4.11: Reply to a question about another university](./media/rId147.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.11: Reply to a question about another university

![Figure 4.12: Browse topics page](./media/rId150.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.12: Browse topics page

![Figure 4.13: Offices and contacts page](./media/rId153.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.13: Offices and contacts page

![Figure 4.14: Staff sign-in page](./media/rId156.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.14: Staff sign-in page

![Figure 4.15: Staff console overview](./media/rId159.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.15: Staff console overview

![Figure 4.16: Knowledge base list](./media/rId162.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.16: Knowledge base list

![Figure 4.17: Answer editor, with source, office, confidence and date checked](./media/rId165.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.17: Answer editor, with source, office, confidence and date checked

![Figure 4.18: Needs review queue, with the closest existing answer for each question](./media/rId168.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.18: Needs review queue, with the closest existing answer for each question

![Figure 4.19: Chat log](./media/rId171.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.19: Chat log

![Figure 4.20: Sources and missing facts page (top of the page)](./media/rId174.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.20: Sources and missing facts page (top of the page)

![Figure 4.21: Settings page, with system details and office contacts](./media/rId177.png){width="5.763888888888889in" height="3.6024300087489065in"}

Figure 4.21: Settings page, with system details and office contacts

![Figure 4.22: Student chat on a phone: home screen and an answer](./media/rId180.png){width="4.6in" height="4.8421052055993in"}

Figure 4.22: Student chat on a phone: home screen and an answer

## 4.8 User Evaluation

**\[TO BE COMPLETED AFTER THE SURVEY. Do not fill this section with estimated or invented figures.\]**

The questionnaire in Appendix D is to be given to at least **\[number, e.g. 20 to 30\]** EBSU students after each completes these five tasks with the chatbot:

1.  find the Post-UTME form fee;
2.  find the cut-off mark for a course of their choice;
3.  ask a question in Pidgin;
4.  find whom to contact about a portal problem;
5.  ask something the bot cannot answer.

Score the System Usability Scale with the script provided (`docs/survey/score_sus.py`) and report the following.

Table 4.9: System Usability Scale results (to be completed)

| **Measure**                                                                    | **Value**                  |
|---------------------------------------------------|---------------------|
| Number of respondents                                                          | **\[n\]**                  |
| Mean SUS score (0 to 100)                                                      | **\[mean\]**               |
| Standard deviation                                                             | **\[sd\]**                 |
| Median                                                                         | **\[median\]**             |
| Respondents scoring 68 or above (the commonly used average benchmark)          | **\[count (percentage)\]** |
| Tasks completed successfully                                                   | **\[count of 5 × n\]**     |
| "The answers were useful" (agree or strongly agree)                            | **\[percentage\]**         |
| "I trust the answers because they show their source" (agree or strongly agree) | **\[percentage\]**         |

: Table 4.9: System Usability Scale results (to be completed)

**\[Summarise the open-ended comments in two or three sentences, and quote one or two representative comments.\]**

## 4.9 Discussion

The results show that the chatbot meets its objectives:

-   It answers most answerable questions correctly: 80.7%, or 82.5% top-1.
-   It declines most questions it cannot answer: 70.0% of out-of-scope questions.
-   It does both much better than keyword search: 78.0% overall against 61.7%.
-   It runs offline, replying in about 6 ms.

The error analysis shows where the remaining errors come from:

-   closely related entries;
-   questions about information the university has not published;
-   Pidgin sentence structure.

All three are fixed by improving the content, which staff can do through the console without changing the program. This is the main practical strength of a retrieval design: the system improves as the knowledge base improves, and every answer stays traceable to an official source.

The comparison with simpler approaches also answers a common question about such projects: whether the "AI" is needed at all.

-   Keyword search gave the right answer to only 63.7% of answerable questions and declined only 55.7% of out-of-scope ones.
-   Sentence embeddings brought the largest gain in matching.
-   The character n-grams, normalisation and other-institution guard brought the gains in handling informal writing and declining questions safely.

# CHAPTER FIVE SUMMARY, CONCLUSION AND RECOMMENDATIONS

## 5.1 Summary

This project designed and implemented a web-based chatbot that answers student enquiries about Ebonyi State University, Abakaliki. It started from a practical problem: information that students need is spread across a website, several portals and offices, some of it unpublished or inconsistent, and keyword search cannot cope with the way students write.

The literature review (Chapter Two) compared rule-based, intent-based, ontology-based, retrieval-based and generative approaches. It concluded that retrieval over a curated, source-cited knowledge base, with a confidence threshold for fallback, best suits an official enquiry service. Such a service must be accurate, accountable, maintainable by staff and able to run offline. The review also found that evaluation is often the weakest part of chatbot studies, and set out what an objective-aligned evaluation should measure.

The analysis and design (Chapter Three) set out:

-   the requirements;
-   a three-layer architecture;
-   an answering algorithm that normalises Pidgin, SMS abbreviations and misspellings, then blends sentence-embedding similarity with character n-gram similarity;
-   a decision step with small talk, an other-institution guard, an answer threshold and office routing;
-   the database and the knowledge base;
-   an evaluation plan with separate development and test sets.

The implementation (Chapter Four) produced a working system:

-   a student chat and a staff console;
-   106 answers in 384 wordings from 47 official pages;
-   18 passing automated tests;
-   a one-command installer.

It runs on one laptop without internet. On 282 held-out questions, it reached:

-   82.5% top-1 accuracy;
-   80.7% of answerable questions answered correctly;
-   70.0% of out-of-scope questions declined;
-   78.0% overall accuracy, against 61.7% for keyword search;
-   a median response time of 5.8 ms.

## 5.2 Conclusion

The objectives set in Section 1.3 were achieved.

1.  **A curated knowledge base from official sources only** was built. It has 106 question-and-answer pairs covering eleven topics, each citing its official source page. 36 items that could not be found and 9 conflicts between pages were documented for the university to resolve.
2.  **A forgiving, honest matching algorithm** was designed. It handles paraphrase, Pidgin, SMS abbreviations and misspellings. When it is not confident, it refers students to the right office instead of guessing.
3.  **A student interface and a staff console** were implemented. Staff maintain answers, turn unanswered questions into new answers or wordings, read the chat log, update office contacts and run the evaluation, all without programming.
4.  **The chatbot was evaluated** on held-out questions, with top-1 accuracy, fallback rate, out-of-scope rejection and a confusion summary by topic and writing style, and compared with five simpler approaches. Each design decision was shown to contribute.
5.  **The system installs with one command and runs fully offline.** A browser test with all outside connections blocked confirmed that it makes no requests beyond the laptop.

It is concluded that a retrieval-based chatbot over a small, curated and source-cited knowledge base is a practical, accurate and accountable way to provide student enquiry services at EBSU. It needs no internet connection and no specialist staff to maintain. Its main limits are those of its content: the remaining errors come mostly from closely related entries, from questions about unpublished information and from Pidgin sentence structure. All three can be reduced by improving the knowledge base, which the system is designed to make easy.

## 5.3 Recommendations

The following are recommended to the university and to anyone deploying the system:

1.  **Verify before deployment.** Check every answer against its live official page using the checklist provided (`docs/KB_VERIFICATION.md`), and record the date checked in the console.
2.  **Fill the missing facts.** Start with the high-priority items in Appendix C:
    -   school fee amounts;
    -   hostel arrangements;
    -   course registration steps;
    -   the contact details of the Bursary, the Admission Unit and Student Affairs. Each fact added turns a fallback into an answer.
3.  **Resolve the conflicts on the official pages**, such as the two acceptance fee figures, so that the website and the chatbot agree.
4.  **Give the knowledge base an owner.** One office, for example the ICT Centre or an information desk in the Registry, should review the queue of unanswered questions weekly. Each office should confirm its own answers at the start of every session, when fees, cut-off marks and dates change.
5.  **Merge closely related answers.** For example, replace the separate cut-off mark entries with one answer that lists every course. This removes the most common type of error.
6.  **Pilot it during the admission period** at a help desk, then make it available on the university network.
7.  **Keep it secure and backed up.** Change the default administrator password, and back up the database file regularly.
8.  **Measure again with real questions.** After a period of use, build a new test set from anonymised real questions in the chat log, and re-run the evaluation each session.

## 5.4 Contribution to Knowledge

This project contributes:

1.  **A curated knowledge base** of 106 EBSU question-and-answer pairs with 384 wordings, each tied to an official source. It comes with a documented list of information the university has not published and of conflicts between its pages.
2.  **A hybrid retrieval method** that combines sentence embeddings, character n-grams and a Pidgin/SMS normaliser. On held-out questions, it outperformed keyword search, embeddings alone and n-grams alone.
3.  **A reusable evaluation protocol** for enquiry chatbots:
    -   separate development and test sets;
    -   deliberately out-of-scope questions;
    -   baselines tuned the same way;
    -   results by topic and by writing style;
    -   overlaps between entries declared before testing.
4.  **An offline, one-command enquiry system** that a Nigerian university can run on existing hardware without recurring costs.

## 5.5 Suggestions for Further Work

1.  **Phones over campus Wi-Fi.** Serve the chatbot over the campus Wi-Fi so that students can use it on their phones, with HTTPS and the server listening on the local network.
2.  **Better Pidgin understanding.** Grow the Pidgin lexicon from the chat log, or test a multilingual sentence-embedding model. Add support for Igbo.
3.  **Re-ranking.** Re-rank the top few matches with a more precise model (a cross-encoder), to separate closely related entries such as the cut-off marks.
4.  **Personalised answers.** Connect the chatbot to the student portal so that a signed-in student can ask about their own registration or results. This needs proper authentication and data protection.
5.  **More channels.** Offer the same knowledge base through WhatsApp or SMS where internet access allows.
6.  **Grounded generation.** Use a generative model with strict grounding to combine two answers or to answer from the student handbook. Every sentence should be tied to a cited passage, and the system should keep the current fallback behaviour.
7.  **Stale answer detection.** Automatically flag answers that mention a past session or date.

# REFERENCES

Entries marked **\[verify\]** could not be fully checked against the publisher's record while this draft was prepared. Confirm the authors, year, title and publication details of each before submission, then delete the marks.

Abu Shawar, B., & Atwell, E. (2007). Chatbots: Are they really useful? *LDV Forum, 22*(1), 29--49. <https://doi.org/10.21248/jlcl.22.2007.88>

Adamopoulou, E., & Moussiades, L. (2020a). Chatbots: History, technology, and applications. *Machine Learning with Applications, 2*, Article 100006. <https://doi.org/10.1016/j.mlwa.2020.100006>

Bangor, A., Kortum, P. T., & Miller, J. T. (2008). An empirical evaluation of the System Usability Scale. *International Journal of Human--Computer Interaction, 24*(6), 574--594. <https://doi.org/10.1080/10447310802205776> **\[verify\]**

Bocklisch, T., Faulkner, J., Pawlowski, N., & Nichol, A. (2017). *Rasa: Open source language understanding and dialogue management* (arXiv:1712.05181). arXiv. <https://arxiv.org/abs/1712.05181> **\[verify\]**

Bojanowski, P., Grave, E., Joulin, A., & Mikolov, T. (2017). Enriching word vectors with subword information. *Transactions of the Association for Computational Linguistics, 5*, 135--146.

Brooke, J. (1996). SUS: A "quick and dirty" usability scale. In P. W. Jordan, B. Thomas, B. A. Weerdmeester, & I. L. McClelland (Eds.), *Usability evaluation in industry* (pp. 189--194). Taylor & Francis. **\[verify\]**

Cavnar, W. B., & Trenkle, J. M. (1994). N-gram-based text categorization. In *Proceedings of SDAIR-94, the 3rd Annual Symposium on Document Analysis and Information Retrieval* (pp. 161--175). **\[verify year, venue and pages\]**

Clarizia, F., Colace, F., Lombardi, M., Pascale, F., & Santaniello, D. (2018). Chatbot: An education support system for student. In A. Castiglione, F. Pop, M. Ficco, & F. Palmieri (Eds.), *Cyberspace safety and security (CSS 2018)* (Lecture Notes in Computer Science, Vol. 11161, pp. 291--302). Springer. <https://doi.org/10.1007/978-3-030-01689-0_23>

Davis, F. D. (1989). Perceived usefulness, perceived ease of use, and user acceptance of information technology. *MIS Quarterly, 13*(3), 319--340. <https://doi.org/10.2307/249008> **\[verify\]**

Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2018). *BERT: Pre-training of deep bidirectional transformers for language understanding* (arXiv:1810.04805). arXiv. <https://arxiv.org/abs/1810.04805>

Dibitonto, M., Leszczynska, K., Tazzi, F., & Medaglia, C. M. (2018). Chatbot in a campus environment: Design of LiSA, a virtual assistant to help students in their university life. In *Human-computer interaction: Interaction technologies (HCI 2018)* (Lecture Notes in Computer Science, Vol. 10903, pp. 103--116). Springer. <https://doi.org/10.1007/978-3-319-91250-9_9> **\[verify authors' initials\]**

Ebonyi State University. (n.d.-a). *About EBSU*. Retrieved October 9, 2026, from <https://ebsu.edu.ng/about-ebsu/>

Ebonyi State University. (n.d.-b). *Faculties*. Retrieved October 9, 2026, from <https://ebsu.edu.ng/faculties/>

Ebonyi State University. (n.d.-c). *EBSU online services portal*. Retrieved October 9, 2026, from <https://services.ebsu.edu.ng/login>

Essel, H. B., Vlachopoulos, D., Tachie-Menson, A., Johnson, E. E., & Baah, P. K. (2022). The impact of a virtual teaching assistant (chatbot) on students' learning in Ghanaian higher education. *International Journal of Educational Technology in Higher Education, 19*, Article 57. <https://doi.org/10.1186/s41239-022-00362-6> **\[verify authors, journal, volume and article number\]**

Goel, A. K., & Polepeddi, L. (2018). Jill Watson: A virtual teaching assistant for online education. In C. Dede, J. Richards, & B. Saxberg (Eds.), *Learning engineering for online education: Theoretical contexts and design-based examples*. Routledge. **\[verify book title, editors and pages\]**

Hendrycks, D., & Gimpel, K. (2017). *A baseline for detecting misclassified and out-of-distribution examples in neural networks* \[Conference paper\]. International Conference on Learning Representations (ICLR 2017). <https://arxiv.org/abs/1610.02136>

Hien, H. T., Cuong, P.-N., Nam, L. N. H., Nhung, H. L. T. K., & Thang, L. D. (2018). Intelligent assistants in higher-education environments: The FIT-EBot, a chatbot for administrative and learning support. In *Proceedings of the Ninth International Symposium on Information and Communication Technology (SoICT 2018)* (pp. 69--76). Association for Computing Machinery. <https://doi.org/10.1145/3287921.3287937> **\[verify authors' initials\]**

Ho, C. C., Lee, H. L., Lo, W. K., & Lui, K. F. A. (2018). Developing a chatbot for college student programme advisement. In *2018 International Symposium on Educational Technology (ISET)* (pp. 52--56). IEEE. <https://doi.org/10.1109/ISET.2018.00021>

Hwang, G.-J., & Chang, C.-Y. (2023). A review of opportunities and challenges of chatbots in education. *Interactive Learning Environments, 31*(7), 4099--4112. <https://doi.org/10.1080/10494820.2021.1952615>

Larson, S., Mahendran, A., Peper, J. J., Clarke, C., Lee, A., Hill, P., Kummerfeld, J. K., Leach, K., Laurenzano, M. A., Tang, L., & Mars, J. (2019). An evaluation dataset for intent classification and out-of-scope prediction. In *Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP)* (pp. 1311--1316). Association for Computational Linguistics. <https://doi.org/10.18653/v1/D19-1131>

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks* (arXiv:2005.11401). arXiv. <https://arxiv.org/abs/2005.11401>

Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to information retrieval*. Cambridge University Press.

Muhammad, S. H., Adelani, D. I., Ruder, S., Ahmad, I. S., Abdulmumin, I., Bello, B. S., Choudhury, M., Emezue, C. C., Abdullahi, S. S., Aremu, A., Jorge, A., & Brazdil, P. (2022). NaijaSenti: A Nigerian Twitter sentiment corpus for multilingual sentiment analysis. In *Proceedings of the Thirteenth Language Resources and Evaluation Conference* (pp. 590--602). European Language Resources Association. **\[verify\]**

Ndubuisi-Obi, I., Ghosh, S., & Jurgens, D. (2019). Wetin dey with these comments? Modeling sociolinguistic factors affecting code-switching behavior in Nigerian online discussions. In *Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics* (pp. 6204--6214). Association for Computational Linguistics. **\[verify\]**

Ogueji, K., & Ahia, O. (2019). *PidginUNMT: Unsupervised neural machine translation from West African Pidgin to English* (arXiv:1912.03444). arXiv. **\[verify\]**

Okonkwo, C. W., & Ade-Ibijola, A. (2021). Chatbots applications in education: A systematic review. *Computers and Education: Artificial Intelligence, 2*, Article 100033. <https://doi.org/10.1016/j.caeai.2021.100033>

Oyewusi, W. F., Adekanmbi, O., & Akinsande, O. (2020). *Semantic enrichment of Nigerian Pidgin English for contextual sentiment classification* (arXiv:2003.12450). arXiv. **\[verify\]**

Ranoliya, B. R., Raghuwanshi, N., & Singh, S. (2017). Chatbot for university related FAQs. In *2017 International Conference on Advances in Computing, Communications and Informatics (ICACCI)* (pp. 1525--1530). IEEE. <https://doi.org/10.1109/ICACCI.2017.8126057>

Reimers, N., & Gurevych, I. (2019). Sentence-BERT: Sentence embeddings using Siamese BERT-networks. In *Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing*. Association for Computational Linguistics. <https://arxiv.org/abs/1908.10084>

Robertson, S., & Zaragoza, H. (2009). The probabilistic relevance framework: BM25 and beyond. *Foundations and Trends in Information Retrieval, 3*(4), 333--389. <https://doi.org/10.1561/1500000019> **\[verify year, volume and pages\]**

Salton, G., & Buckley, C. (1988). Term-weighting approaches in automatic text retrieval. *Information Processing & Management, 24*(5), 513--523. <https://doi.org/10.1016/0306-4573(88)90021-0> **\[verify\]**

Turing, A. M. (1950). Computing machinery and intelligence. *Mind, 59*(236), 433--460. <https://doi.org/10.1093/mind/LIX.236.433>

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, L., & Polosukhin, I. (2017). *Attention is all you need* (arXiv:1706.03762). arXiv. <https://arxiv.org/abs/1706.03762>

Wang, W., Wei, F., Dong, L., Bao, H., Yang, N., & Zhou, M. (2020). MiniLM: Deep self-attention distillation for task-agnostic compression of pre-trained transformers. In *Advances in Neural Information Processing Systems 33* (pp. 5776--5788). **\[verify\]**

Weizenbaum, J. (1966). ELIZA---A computer program for the study of natural language communication between man and machine. *Communications of the ACM, 9*(1), 36--45. <https://doi.org/10.1145/365153.365168>

Wollny, S., Schneider, J., Di Mitri, D., Weidlich, J., Rittberger, M., & Drachsler, H. (2021). Are we there yet? -- A systematic literature review on chatbots in education. *Frontiers in Artificial Intelligence, 4*, Article 654924. <https://doi.org/10.3389/frai.2021.654924> **\[verify authors' initials\]**

# APPENDICES

## Appendix A: Key Source Code

The complete source code is in the project repository. The listings below are the parts that implement the answering algorithm of Section 3.7.4.

### A.1 Hybrid scoring (backend/app/retriever.py)

    def variant_scores(self, normalized_query: str) -> tuple[np.ndarray, np.ndarray]:
        """Per-variant (dense, lexical) similarities for an already-prepared query."""
        if not self.variant_text:
            empty = np.zeros(0, dtype=np.float32)
            return empty, empty
        q = self.embed_fn([normalized_query])[0]
        dense = self.dense_matrix @ q
        lexical = self.char_index.scores(normalized_query)
        return dense, lexical

    def entry_scores(self, dense: np.ndarray, lexical: np.ndarray,
                     alpha: float) -> tuple[np.ndarray, np.ndarray]:
        """Best hybrid score per entry, and which variant produced it."""
        combined = alpha * dense + (1.0 - alpha) * lexical
        n = len(self.entry_ids)
        best = np.full(n, -1.0, dtype=np.float32)
        best_variant = np.full(n, -1, dtype=np.int32)
        # Sort variants by entry, best score first;
        # the first row of each entry is its best variant.
        order = np.lexsort((-combined, self.variant_entry))
        entries_sorted = self.variant_entry[order]
        first = np.ones(len(order), dtype=bool)
        first[1:] = entries_sorted[1:] != entries_sorted[:-1]
        best_variant[entries_sorted[first]] = order[first]
        best[entries_sorted[first]] = combined[order[first]]
        return best, best_variant

### A.2 Decision step (backend/app/engine.py, abridged)

    result = self.search(question, k=5)
    best = result.best
    smalltalk = detect_smalltalk(result.normalized)
    other = None if smalltalk else other_institution(result.normalized)

    if smalltalk:
        decision = "smalltalk"
        reply.update(type="smalltalk", text=SMALLTALK_REPLIES[smalltalk])
    elif other:
        # Names another institution: say so instead of answering with an EBSU fact.
        reply.update(type="fallback", reason="other_institution",
                     text=guard_reply(other))
    elif best and best.score >= params.threshold:
        decision = "answered"
        entry = self.entries[best.entry_id]
        reply.update(type="answer", text=entry["answer"],
                     source={"url": entry["source_url"], "title": entry["source_title"],
                             "date": entry["source_date"]})
    else:
        office = self.route_office(result.normalized, best.entry_id if best else None,
                                   best.score if best else 0.0)
        reply.update(type="fallback", reason="low_score",
                     text="I've passed your question to the EBSU team so an answer "
                          "can be added. Meanwhile, the office below can help.",
                     office=self.public_office(office))
    # Every exchange is logged; low-score fallbacks open a review item.

### A.3 Normalisation (backend/app/normalizer.py)

    def normalize(self, text: str) -> Normalized:
        changes: list[dict] = []
        s = self.clean(text)
        # Pidgin/SMS phrases, longest first
        for pattern, src, dst in self._phrase_patterns:
            if pattern.search(s):
                s = pattern.sub(dst, s)
                changes.append({"from": src, "to": dst, "kind": "phrase"})
        out: list[str] = []
        tokens = s.split()
        for i, token in enumerate(tokens):
            digit = self._digit_word(tokens, i)    # "4" -> "for" between words
            if digit:
                changes.append({"from": token, "to": digit, "kind": "lexicon"})
                out.append(digit)
                continue
            if token in self.words:    # single-word lexicon
                dst = self.words[token]
                if dst != token:
                    changes.append({"from": token, "to": dst or "(dropped)",
                                    "kind": "lexicon"})
                if dst:
                    out.append(dst)
                continue
            fixed = self._correct(token)    # spelling, against the bot's vocabulary
            if fixed:
                changes.append({"from": token, "to": fixed, "kind": "spelling"})
                out.append(fixed)
            else:
                out.append(token)
        return Normalized(" ".join(" ".join(out).split()), changes)

## Appendix B: Sample of the Test Questions

Table B.1: Sample of the held-out test questions and the chatbot's results

| **ID** | **Question**                                                                             | **Style** | **Correct answer**                                                            | **Result**                         |
|-------|----------------------|-----------|-------------------|--------------|
| T001   | Is the EBSU post UTME form still on sale? I want to buy it this week.                    | English   | adm-001: When is the EBSU Post-UTME application for 2026/2027?                | Answered correctly                 |
| T005   | I just finished WAEC and my result is not out yet. Can I still apply for EBSU post UTME? | English   | adm-003: Can I apply for the EBSU Post-UTME while awaiting my O'level result? | Answered correctly                 |
| T009   | Can someone explain the steps to fill the EBSU post UTME form online?                    | English   | adm-005: How do I apply for the EBSU Post-UTME?                               | Answered correctly                 |
| T003   | I no pick EBSU as first choice for JAMB, I fit still do their post UTME?                 | Pidgin    | adm-002: Who can apply for the EBSU Post-UTME screening?                      | Answered correctly                 |
| T006   | My NECO result never comot, e fit stop me from applying for EBSU screening?              | Pidgin    | adm-003: Can I apply for the EBSU Post-UTME while awaiting my O'level result? | Answered correctly                 |
| T007   | Abeg EBSU screening form na how much? I wan pay today                                    | Pidgin    | adm-004: How much is the EBSU Post-UTME form?                                 | Answered correctly                 |
| T004   | I scored 148 in UTME, am I qualifed to registar for ebsu post utme screning?             | Misspelt  | adm-002: Who can apply for the EBSU Post-UTME screening?                      | Answered correctly                 |
| T008   | what is the amout for ebsu post utme scrrening and were do i pay                         | Misspelt  | adm-004: How much is the EBSU Post-UTME form?                                 | Answered with adm-002 (score 0.83) |
| T011   | what is the webiste link for appying to ebsu for 2026/2027 admision                      | Misspelt  | adm-006: Where do I apply online for EBSU admission?                          | Answered correctly                 |
| T002   | pls wen is d deadline 4 ebsu post utme reg dis yr                                        | SMS-style | adm-001: When is the EBSU Post-UTME application for 2026/2027?                | Answered correctly                 |
| T010   | hw do i generate d invoice n fill d post utme form on ebsu portal                        | SMS-style | adm-005: How do I apply for the EBSU Post-UTME?                               | Answered correctly                 |
| T019   | hw do i chk if i hv been admitted in2 ebsu                                               | SMS-style | adm-010: How do I check my EBSU admission status?                             | Answered correctly                 |
| T213   | Who won the Champions League final last season?                                          | English   | Out of scope                                                                  | Correctly declined                 |
| T214   | How do I cook egusi soup with ugu leaves?                                                | English   | Out of scope                                                                  | Correctly declined                 |
| T248   | How much is hostel accommodation for 100 level students at EBSU?                         | English   | Out of scope                                                                  | Answered with hos-001 (score 0.70) |
| T249   | When will the second semester exam timetable for 300 level be released?                  | English   | Out of scope                                                                  | Correctly declined                 |

: Table B.1: Sample of the held-out test questions and the chatbot's results

The full set of 282 test questions is in `knowledge/eval/test_set.csv`, and every error is listed on the evaluation page and in `docs/results/evaluation.json`.

## Appendix C: Information Not Found on the Official Pages

36 items were searched for on the official EBSU pages and not found, and 9 conflicts were found between pages. Table C.1 lists the 10 high-priority items; the full lists are in `knowledge/MISSING_FACTS.md`.

Table C.1: High-priority information not found on the official pages

| **Area**        | **Information needed**                                                                                               | **Where to get it**                                                          |
|--------------|-----------------------------|-----------------------------|
| School fees     | School fee amounts for each faculty and level (new and returning students; indigene and non-indigene if they differ) | Bursary Unit, or the 'Schedule of Fees' page on ebsu.edu.ng                  |
| School fees     | Current (2026/2027) acceptance fee by course                                                                         | Bursary Unit or Admission Unit; the amount on a 2026/2027 acceptance invoice |
| Hostels         | Hostel accommodation for ordinary students: availability, how to apply or book, cost, hostel names, rules            | Student Affairs or Hostel management; student handbook                       |
| Contacts        | Bursary Unit phone, email and office location                                                                        | Bursary Unit                                                                 |
| Contacts        | Admission Unit / Admissions Office phone, email and office location                                                  | Admission Unit                                                               |
| Contacts        | Exams and Records (Academic Affairs) office: name, phone, email, location                                            | Registry                                                                     |
| Contacts        | Dean of Student Affairs / Student Affairs office contact                                                             | Student Affairs                                                              |
| Exams & results | Academic calendar dates for 2026/2027 (resumption, registration deadlines, examinations)                             | Academic calendar from the Registry; ebsu.edu.ng/calendars/                  |
| Exams & results | Undergraduate grading system (score bands, grade points) and classes of degree                                       | Student handbook / departmental handbook                                     |
| Registration    | Course registration steps, deadlines, late registration penalty and who approves                                     | Student handbook, ICT support, departments                                   |

: Table C.1: High-priority information not found on the official pages

Table C.2: Conflicts between official pages

| **Topic**                  | **Conflict**                                                                                                                         | **How the chatbot handles it**                                                                      |
|-------------------|--------------------------------|---------------------|
| Acceptance fee             | The Admission Procedures page shows a table with N50,050 (Medicine, Law, Nursing, MLS) / N30,050 (others) but its text says N30,000. | Confirm the current amount with the Bursary.                                                        |
| Admissions support phone   | Two summaries of the admissions support page disagree on a third number: +2348067664449 vs +234 806 476 4449.                        | Left out of the bot until checked.                                                                  |
| DVC (Academics)            | ebsu.edu.ng names Prof. Ike-Elechi Ogba; aihps.ebsu.edu.ng names Prof. C. Jesse Uneke.                                               | The bot quotes the ebsu.edu.ng page and says to confirm.                                            |
| DVC (Administration)       | Two official pages name different people (Prof. Happiness Oselebe and Prof. Michael Ajanwachukwu).                                   | Not in the bot.                                                                                     |
| Cut-off marks 2025/2026    | Two pages carry the same 2025/2026 title with different figures (general 150 vs 140).                                                | The bot uses the 2026/2027 list; 2025/2026 figures come from the page whose general cut-off is 150. |
| CAPS acceptance window     | 2026/2027 notice: two weeks. 2025/2026 notice: four weeks.                                                                           | The bot gives the newer two-week rule and mentions the older one.                                   |
| International Office phone | Summaries gave +234 (0)703 922 0960 and +234 (0)703 926 9392.                                                                        | No phone given by the bot.                                                                          |
| University Librarian       | One summary named Dr. Victoria Nwali Chukwu; another search found no name.                                                           | Not in the bot.                                                                                     |
| Health Services email      | <registrar@ebsu-edu.net> on the Health and Safety page (not the university's domain).                                                | Not given to students.                                                                              |

: Table C.2: Conflicts between official pages

## Appendix D: Student Feedback Questionnaire

**Purpose.** This questionnaire is part of a final year project in the Department of Computer Science, Ebonyi State University. It asks what you think of the EBSU Enquiry Bot, a chatbot that answers questions about the university.

**Your rights.** Taking part is voluntary, and you can stop at any time. Do not write your name, registration number or phone number anywhere. Your answers are used only for the project report. It takes about 10 minutes.

Respondent number (filled in by the researcher): \_\_\_\_\_\_\_\_

### Section A: About you

Tick one box per question.

**A1. Your level:** ☐ Prospective student ☐ 100 ☐ 200 ☐ 300 ☐ 400 ☐ 500 or above ☐ Postgraduate

**A2. Your faculty:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**A3. How often do you look for EBSU information online (website, portals)?** ☐ Every week ☐ Every month ☐ A few times a session ☐ Rarely or never

**A4. Device you used for this test:** ☐ Phone ☐ Laptop or desktop

### Section B: Tasks

Use the chatbot to do each task. Then tick whether you found what you needed.

| **Task**                                                                                            | **Found it** | **Partly** | **Did not find it** |
|------------------------------------------|-----------|---------|-----------|
| B1. Find how much the EBSU Post-UTME form costs.                                                    | ☐            | ☐          | ☐                   |
| B2. Find the cut-off mark for a course you are interested in.                                       | ☐            | ☐          | ☐                   |
| B3. Ask any question in Pidgin, the way you would ask a friend.                                     | ☐            | ☐          | ☐                   |
| B4. Find whom to contact when the student portal is not working.                                    | ☐            | ☐          | ☐                   |
| B5. Ask something you think the chatbot will not know. Did it tell you clearly where to go instead? | ☐            | ☐          | ☐                   |

### Section C: Using the chatbot

Circle one number for each statement: 1 = strongly disagree, 2 = disagree, 3 = neutral, 4 = agree, 5 = strongly agree.

|     | **Statement**                                                                               | **1** | **2** | **3** | **4** | **5** |
|------|-------------------------------------|------|------|------|------|------|
| C1  | I think that I would like to use this chatbot frequently.                                   | 1     | 2     | 3     | 4     | 5     |
| C2  | I found the chatbot unnecessarily complex.                                                  | 1     | 2     | 3     | 4     | 5     |
| C3  | I thought the chatbot was easy to use.                                                      | 1     | 2     | 3     | 4     | 5     |
| C4  | I think that I would need the support of a technical person to be able to use this chatbot. | 1     | 2     | 3     | 4     | 5     |
| C5  | I found the various functions in this chatbot were well integrated.                         | 1     | 2     | 3     | 4     | 5     |
| C6  | I thought there was too much inconsistency in this chatbot.                                 | 1     | 2     | 3     | 4     | 5     |
| C7  | I would imagine that most people would learn to use this chatbot very quickly.              | 1     | 2     | 3     | 4     | 5     |
| C8  | I found the chatbot very cumbersome to use.                                                 | 1     | 2     | 3     | 4     | 5     |
| C9  | I felt very confident using the chatbot.                                                    | 1     | 2     | 3     | 4     | 5     |
| C10 | I needed to learn a lot of things before I could get going with this chatbot.               | 1     | 2     | 3     | 4     | 5     |

### Section D: Usefulness and trust

Use the same scale: 1 = strongly disagree to 5 = strongly agree.

|     | **Statement**                                                                                 | **1** | **2** | **3** | **4** | **5** |
|------|--------------------------------------|------|------|------|------|------|
| D1  | The chatbot's answers were useful to me.                                                      | 1     | 2     | 3     | 4     | 5     |
| D2  | The chatbot understood my questions even when I used Pidgin or abbreviations.                 | 1     | 2     | 3     | 4     | 5     |
| D3  | Seeing the source page made me trust the answers.                                             | 1     | 2     | 3     | 4     | 5     |
| D4  | When the chatbot could not answer, it told me clearly where to go.                            | 1     | 2     | 3     | 4     | 5     |
| D5  | Using the chatbot would save me time compared with visiting offices or searching the website. | 1     | 2     | 3     | 4     | 5     |
| D6  | I would recommend the chatbot to other EBSU students.                                         | 1     | 2     | 3     | 4     | 5     |

### Section E: Your comments

**E1. What did you like most about the chatbot?**

**E2. Which question did it fail to answer, or answer wrongly?**

**E3. What should be improved?**

*Thank you for your time.*

## Appendix E: Installation and User Guide

### E.1 Installing and starting

1.  Install Python 3.10 or newer from python.org. For the first run only, also install Node.js 20.9 or newer from nodejs.org.
2.  Copy the project folder to the laptop.
3.  With internet access, open a terminal in the folder and run `python run.py` (on Windows, `py run.py`). The first run installs everything, downloads the language model (about 90 MB), builds the pages and runs the evaluation. This takes a few minutes.
4.  The browser opens the student chat at <http://localhost:8000>. The staff console is at <http://localhost:8000/admin/>.
5.  Run `python run.py --check` to confirm that everything needed offline is present. From then on, `python run.py` starts the system in seconds without internet.

### E.2 Using the student chat

-   Click a suggested question, or type a question in your own words and press Enter.
-   Each answer shows its source; click the source to open the official page.
-   Click **Why this answer?** to see how the answer was chosen.
-   Use the thumbs to rate an answer. A thumbs-down sends the question to staff for review.
-   If the chatbot cannot answer, contact the office it names.
-   Use **Browse topics** to see every question the chatbot can answer, and **Offices & contacts** for contact details.

### E.3 Using the staff console

1.  Sign in with the administrator account. The first sign-in is `admin` with the password `ebsu-admin`. Change it at once in **Settings**.
2.  **Overview** shows the number of answers, the questions asked, the share answered and the number waiting for review.
3.  **Knowledge base** lists all answers. Click one to edit it, or click **New answer**. Always fill in the source page, its title and date, and the office.
4.  **Needs review** lists questions the chatbot could not answer and answers students marked as not helpful, grouped by similarity. For each item you can:
    -   add the question as another wording of an existing answer;
    -   write a new answer;
    -   dismiss it.
5.  **Chat log** shows every question, the decision, the score and the office suggested.
6.  **Evaluation** shows the accuracy results and can re-run the evaluation after the knowledge base changes.
7.  **Sources** lists the official pages used and the information still missing.
8.  **Settings** shows how the chatbot is configured and lets you correct office contact details.

### E.4 Updating the knowledge base from files

Answers can also be edited in `knowledge/knowledge_base.json`, office details in `knowledge/offices.json` and Pidgin or SMS rules in `knowledge/lexicon.json`. After editing, run `python run.py --reseed` to load the files into the database. The console can export and import the knowledge base as JSON or CSV.
