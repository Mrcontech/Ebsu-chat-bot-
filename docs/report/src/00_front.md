::: {custom-style="Title Page"}
DESIGN AND IMPLEMENTATION OF A WEB-BASED AI-POWERED CHATBOT FOR STUDENT ENQUIRY SERVICES IN EBONYI STATE UNIVERSITY, ABAKALIKI
:::

::: {custom-style="Title Page Body"}
BY

**[STUDENT'S FULL NAME]**

**[REGISTRATION NUMBER]**

A PROJECT SUBMITTED TO THE DEPARTMENT OF COMPUTER SCIENCE, FACULTY OF SCIENCE, EBONYI STATE UNIVERSITY, ABAKALIKI, IN PARTIAL FULFILMENT OF THE REQUIREMENTS FOR THE AWARD OF THE DEGREE OF BACHELOR OF SCIENCE (B.Sc.) IN COMPUTER SCIENCE

[MONTH, YEAR]
:::

\newpage

::: {custom-style="Front Heading"}
CERTIFICATION
:::

This is to certify that this project, titled "Design and Implementation of a Web-Based AI-Powered Chatbot for Student Enquiry Services in Ebonyi State University, Abakaliki", was carried out by **[STUDENT'S FULL NAME]** with registration number **[REGISTRATION NUMBER]** in the Department of Computer Science, Faculty of Science, Ebonyi State University, Abakaliki, and meets the requirements for the award of the Bachelor of Science (B.Sc.) degree in Computer Science.

::: {custom-style="Signature"}
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**[SUPERVISOR'S NAME]**\
Supervisor\
Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**[HEAD OF DEPARTMENT'S NAME]**\
Head of Department\
Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**[EXTERNAL EXAMINER'S NAME]**\
External Examiner\
Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
:::

\newpage

::: {custom-style="Front Heading"}
DECLARATION
:::

I, **[STUDENT'S FULL NAME]**, declare that this project was carried out by me under the supervision of **[SUPERVISOR'S NAME]**, and that all sources used are acknowledged in the references. **[Adapt this declaration to your department's template and its policy on AI-assisted writing and coding, and disclose the tools you used where that policy requires it.]**

::: {custom-style="Signature"}
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\
**[STUDENT'S FULL NAME]**\
Student\
Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
:::

\newpage

::: {custom-style="Front Heading"}
DEDICATION
:::

**[Write your dedication here.]**

\newpage

::: {custom-style="Front Heading"}
ACKNOWLEDGEMENTS
:::

**[Thank your supervisor, the Head of Department and lecturers of the Department of Computer Science, the students who took part in the evaluation survey, and your family and friends. Keep it to one page.]**

\newpage

::: {custom-style="Front Heading"}
ABSTRACT
:::

::: {custom-style="Abstract"}
Students of Ebonyi State University (EBSU), Abakaliki, look for information on admission, fees, registration, courses and other matters across a main website, several separate portals and offices whose contact details are not always published. This project designed and implemented a web-based chatbot that answers such enquiries from a curated knowledge base of 106 question-and-answer pairs (384 question wordings) taken from 47 official EBSU web pages, with every answer citing its source. The chatbot is retrieval-based rather than generative. A student's question is normalised for Nigerian Pidgin, SMS abbreviations and spelling errors, encoded with the all-MiniLM-L6-v2 sentence-embedding model and compared with every stored wording, using a weighted blend of embedding similarity and character n-gram similarity. The stored answer is returned only when the best score reaches a threshold chosen on a development set; otherwise the chatbot refers the student to the most relevant office and queues the question for staff. A staff console supports editing the knowledge base, turning unanswered questions into new answers, reading the chat log and re-running the evaluation. The system was built with Next.js (TypeScript), Python (FastAPI) and SQLite, and runs fully offline on one laptop. On a held-out set of 282 student-style questions (212 answerable and 70 out of scope) written in plain English, Pidgin, misspelt and abbreviated forms, the best match was correct for 82.5% of answerable questions, and the correct answer was among the top three for 95.8%. With the threshold applied, 80.7% of answerable questions were answered correctly and 70.0% of out-of-scope questions were declined, for an overall accuracy of 78.0%, against 61.7% for a keyword search of the kind used on FAQ pages. The median response time was 5.8 milliseconds. The results show that a small, curated, source-cited knowledge base with a confidence threshold can give accurate and accountable enquiry support without internet access, and that the knowledge base can grow from the questions students actually ask.
:::

::: {custom-style="Abstract"}
**Keywords:** chatbot, information retrieval, sentence embeddings, student enquiry services, Nigerian Pidgin, Ebonyi State University
:::

\newpage

::: {custom-style="Front Heading"}
TABLE OF CONTENTS
:::

[[TOC]]

\newpage

::: {custom-style="Front Heading"}
LIST OF TABLES
:::

[[LOT]]

\newpage

::: {custom-style="Front Heading"}
LIST OF FIGURES
:::

[[LOF]]

\newpage

::: {custom-style="Front Heading"}
LIST OF ABBREVIATIONS
:::

| Abbreviation | Meaning                                 |
|---|---|
| AI               | Artificial Intelligence                     |
| AIML             | Artificial Intelligence Markup Language     |
| API              | Application Programming Interface           |
| CAPS             | Central Admissions Processing System (JAMB) |
| DFD              | Data-Flow Diagram                           |
| EBSU             | Ebonyi State University                     |
| ERD | Entity Relationship Diagram |
| FAQ              | Frequently Asked Questions                  |
| JAMB             | Joint Admissions and Matriculation Board    |
| JSON             | JavaScript Object Notation                  |
| LLM              | Large Language Model                        |
| MRR              | Mean Reciprocal Rank                        |
| NLP              | Natural Language Processing                 |
| NOUN | National Open University of Nigeria |
| ONNX             | Open Neural Network Exchange                |
| OOS              | Out of scope                                |
| RAG              | Retrieval-Augmented Generation              |
| SMS              | Short Message Service                       |
| SQL              | Structured Query Language                   |
| SUS              | System Usability Scale                      |
| TAM | Technology Acceptance Model |
| TF-IDF           | Term Frequency-Inverse Document Frequency   |
| UML | Unified Modelling Language |
| UTME             | Unified Tertiary Matriculation Examination  |
