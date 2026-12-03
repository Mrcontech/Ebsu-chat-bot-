# CHAPTER SIX: SUMMARY, CONCLUSION AND RECOMMENDATIONS

## 6.1 Summary

This study designed and implemented a web-based, AI-powered chatbot for student enquiry services at Ebonyi State University, Abakaliki. It was motivated by a practical problem. Information that students need about admission, fees, registration, courses, examinations, transcripts and contacts is spread across a main website, five portals and several offices; some of it is unpublished or inconsistent; and keyword search cannot cope with the way students write.

**Chapter One** introduced the study, stated the problem, and set out the aim and five objectives.

**Chapter Two** reviewed the literature:
- The conceptual framework explained chatbots and their classification, student enquiry services, natural language processing and text normalisation, information retrieval, character n-grams, sentence embeddings, similarity measures, confidence thresholds and Nigerian Pidgin.
- The theoretical framework rested on the vector space model, the Technology Acceptance Model and the DeLone and McLean model of information systems success.
- The empirical review examined twenty-three studies, nine of them from Africa, and identified the gap this study fills.

**Chapter Three** described the iterative prototyping methodology. It analysed the existing enquiry system and the proposed system, with diagrams of their components and relationships and their advantages and disadvantages, and specified the requirements of the new system.

**Chapter Four** presented the design of the system and its implementation in Python (FastAPI), Next.js (TypeScript) and SQLite:
- the architecture, the answering algorithm and the sequence of operations;
- the input forms, the output screens and reports, the nine-table database and the menu structure.

**Chapter Five** reported the testing and evaluation:
- all functional test cases and automated tests passed;
- on 282 held-out questions the chatbot handled 78.0% correctly, against 61.7% for keyword search, with a median response time of 5.8 milliseconds.

## 6.2 Summary of Achievements

The achievements of the study are itemised below against the objectives stated in Section 1.3.

1. **Objective 1: To build a curated knowledge base of question-and-answer pairs from official EBSU sources only, with every answer citing its source page.**
   - A knowledge base of 106 question-and-answer pairs, with 384 alternative question wordings, was built from 47 official EBSU pages.
   - It covers eleven topics: admission, school fees, registration, courses and departments, postgraduate studies, examinations and results, transcripts, hostels, student life, contacts and general information.
   - Every answer records and displays its source page, title and date.
   - 36 items that students need but that are not published, and 9 conflicts between official pages, were documented for the university to resolve.

2. **Objective 2: To design a retrieval-based matching algorithm that tolerates paraphrase, Nigerian Pidgin, SMS abbreviations and misspellings, and that refers the student to the relevant office when it is not confident.**
   - A hybrid matching algorithm was designed. It combines Pidgin/SMS normalisation (70 phrases and 144 words), spelling correction, sentence-embedding similarity and character n-gram similarity, with a confidence threshold of 0.51.
   - Below the threshold, the student is referred to the most relevant of nine offices, and the question is queued for staff.
   - The best match was correct for 82.5% of answerable test questions, and 70.0% of out-of-scope questions were correctly declined.

3. **Objective 3: To implement a web interface for students and a console for staff to maintain the knowledge base, turn unanswered questions into answers and monitor usage.**
   - A student chat interface was implemented, with suggested questions, sourced answer cards, fallback referral cards, "Why this answer?" explanations, topic browsing and office contacts. It works on laptops and phones.
   - A staff console was implemented, with seven pages: Overview, Knowledge base, Needs review, Chat log, Evaluation, Sources and Settings.
   - All twelve functional test cases passed. The test showed that an unanswered question can be turned into an answer in one action.

4. **Objective 4: To evaluate the chatbot on held-out student-style questions and compare it with simpler approaches, measuring top-1 accuracy, the fallback rate, out-of-scope rejection and a confusion summary by topic.**
   - The chatbot was evaluated once on 282 held-out questions (212 answerable, 70 out of scope) in four writing styles, after tuning on a separate set of 142 questions. Results:
     - top-1 accuracy 82.5%;
     - top-3 accuracy 95.8%;
     - answered correctly 80.7%;
     - out-of-scope declined 70.0%;
     - fallback rate 19.5%;
     - overall accuracy 78.0%.
   - Results were also reported by topic, by writing style and as a confusion summary by topic.
   - The full system outperformed keyword search (61.7%), character n-grams alone (71.6%) and sentence embeddings alone (73.8%).

5. **Objective 5: To package the system so that it installs with one command and runs fully offline on a single laptop.**
   - The system installs and starts with one command (`python run.py`).
   - It runs entirely on one laptop. An offline test with all outside connections blocked made no requests beyond the laptop.
   - It replies in a median of 5.8 milliseconds, and uses about 235 MB of memory.

## 6.3 Conclusion

The study set out to provide EBSU students with an enquiry service that is accurate, accountable, available at all times, forgiving of how they write, maintainable by staff and independent of internet access. The achievements in Section 6.2 show that all five objectives were met.

It is concluded that a retrieval-based chatbot over a small, curated and source-cited knowledge base is a practical and effective way to provide student enquiry services in a Nigerian university:
- It answered most student questions correctly, including questions in Pidgin and SMS shorthand.
- It declined most questions it could not answer, instead of guessing.
- It clearly outperformed the keyword search on which FAQ pages rely.
- It did all of this on an ordinary laptop with no internet connection and no recurring cost.

The remaining errors come mainly from three sources:
- answers that differ by a single detail;
- questions about information the university has not published;
- Pidgin sentence structure.

All three can be reduced by improving the content of the knowledge base, which the system makes easy for staff to do.

## 6.4 Contribution to Knowledge

This study contributes the following:

1. **A curated EBSU knowledge base.** It contains 106 question-and-answer pairs (384 wordings), each tied to an official source, together with a documented list of unpublished information and of conflicts between the university's own pages.
2. **A hybrid retrieval method suited to Nigerian students' writing.** It combines Pidgin/SMS normalisation, sentence embeddings and character n-grams. On held-out questions, it outperformed keyword search, embeddings alone and n-grams alone.
3. **A reusable evaluation protocol for enquiry chatbots.** It uses:
   - separate development and test sets;
   - deliberately out-of-scope questions;
   - baselines tuned in the same way;
   - results by topic and by writing style.
4. **An offline, low-cost deployment model.** A Nigerian university can run an AI enquiry service on existing hardware, with student questions kept on its own machine.

## 6.5 Recommendations

The following are recommended to Ebonyi State University and to anyone deploying the system:

1. **Verify before deployment.** Each answer should be checked against its live official page and the date of the check recorded, because the facts were collected from search-engine excerpts.
2. **Publish the missing information.** The university should publish the information students need most, starting with:
   - school fee amounts;
   - hostel arrangements;
   - course registration steps;
   - the contact details of the Bursary, the Admission Unit and Student Affairs.

   Each published fact turns a fallback into an answer.
3. **Resolve conflicting pages,** such as the two acceptance-fee figures, so that the website and the chatbot agree.
4. **Assign an owner to the knowledge base.** One office, such as the ICT Centre or an information desk in the Registry, should review the queue of unanswered questions weekly. Each office should confirm its answers at the start of every session.
5. **Merge closely related answers,** for example the separate cut-off mark entries, into single answers that list every course. This removes the most common type of error.
6. **Pilot the system during the admission period** at a help desk, then host it on the university network for campus-wide access.
7. **Secure and back up the system.** Change the default administrator password and back up the database file regularly.
8. **Re-evaluate with real questions.** After a period of use, re-evaluate the system with a new test set built from anonymised real questions in the chat log, and with the student questionnaire.

## 6.6 Suggestions for Further Work

Further work could:
1. serve the chatbot over the campus Wi-Fi network so that students can use it on their own phones;
2. grow the Pidgin lexicon from real questions, test a multilingual sentence-embedding model, and add support for Igbo;
3. re-rank the closest matches with a more precise model to separate near-identical entries;
4. connect the chatbot to the student portal, with proper authentication, so that it can answer questions about a student's own registration or results;
5. offer the same knowledge base through WhatsApp or SMS where internet access allows;
6. investigate grounded generative answering that combines several answers while citing every source;
7. automatically flag answers that refer to past sessions or dates.
