# CHAPTER ONE: INTRODUCTION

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
3.  **Test questions.** The development and test questions were written to imitate the way students phrase questions in English, Pidgin, misspellings and abbreviations. They were not collected from real students. The student survey in Chapter Five will add real users' views.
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

The project report is organised in six chapters. **Chapter One** introduces the study: its background, the problem, the aim and objectives, significance, scope, limitations and definitions of terms.

**Chapter Two** reviews related literature under the conceptual framework (the concepts and techniques on which the system rests), the theoretical framework (the theories that guide its design and evaluation) and the empirical review (studies that built and evaluated similar systems), and identifies the gap this study fills.

**Chapter Three** presents the research methodology and a detailed analysis of the existing system and the proposed system, with diagrams of their parts, their relationships, and their advantages and disadvantages, together with the requirements of the new system.

**Chapter Four** presents the design of the system (architecture, algorithm, input design, output design, database design and menu design) and its implementation.

**Chapter Five** reports the testing of the system, the evaluation results and a discussion of the findings.

**Chapter Six** summarises the work, lists the achievements against the stated objectives, and gives the conclusion and recommendations.

