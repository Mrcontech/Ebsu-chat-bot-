# CHAPTER SIX: SUMMARY, CONCLUSION AND RECOMMENDATIONS

## 6.1 Summary

This study designed and implemented a web-based, AI-powered chatbot for student enquiry services at Ebonyi State University, Abakaliki. It was motivated by a practical problem. Information that students need is spread across a main website, five portals and several offices; some of it is unpublished or inconsistent; and keyword search cannot cope with the way students write.

**Chapter One** stated the problem, the aim and five objectives.

**Chapter Two** reviewed the literature:
- a conceptual framework of chatbots, retrieval, embeddings, normalisation and Nigerian Pidgin;
- a theoretical framework built on the vector space model, the Technology Acceptance Model and the DeLone and McLean model;
- an empirical review of twenty-three studies, nine of them from Africa.

**Chapter Three** analysed the existing and proposed systems with diagrams, and specified the requirements.

**Chapter Four** presented the architecture, algorithm, input, output, database and menu designs, and the implementation in Python (FastAPI), Next.js (TypeScript) and SQLite.

**Chapter Five** reported the results. All tests passed, and the chatbot handled 78.0% of 282 held-out questions correctly, against 61.7% for keyword search.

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

It is concluded that a retrieval-based chatbot over a small, curated and source-cited knowledge base is a practical and effective way to provide student enquiry services in a Nigerian university: It answered most student questions correctly, including questions in Pidgin and SMS shorthand; It declined most questions it could not answer, instead of guessing; It clearly outperformed the keyword search on which FAQ pages rely; and It did all of this on an ordinary laptop with no internet connection and no recurring cost.

The remaining errors come mainly from three sources: answers that differ by a single detail, questions about information the university has not published and Pidgin sentence structure.

All three can be reduced by improving the content of the knowledge base, which the system makes easy for staff to do.

The study contributes a curated, source-cited EBSU knowledge base with a documented list of unpublished and conflicting information; a hybrid retrieval method suited to Nigerian students' writing; a reusable evaluation protocol for enquiry chatbots, with separate development and test sets, out-of-scope questions and tuned baselines; and an offline, low-cost deployment model that a Nigerian university can run on existing hardware.

## 6.4 Recommendations

The following are recommended to Ebonyi State University:

1. **Verify before deployment:** check each answer against its live official page and record the date of the check.
2. **Publish the missing information,** starting with school fee amounts, hostel arrangements, course registration steps and the contacts of the Bursary, Admission Unit and Student Affairs; each published fact turns a fallback into an answer.
3. **Resolve conflicting pages,** such as the two acceptance-fee figures.
4. **Assign an owner to the knowledge base,** such as the ICT Centre, to review unanswered questions weekly, with each office confirming its answers every session.
5. **Merge closely related answers,** such as the cut-off mark entries, to remove the most common error.
6. **Pilot the system during admission** at a help desk, then host it on the university network.
7. **Secure and back up the system,** and re-evaluate it with anonymised real questions and the student questionnaire.

## 6.5 Suggestions for Further Work

Further work could serve the chatbot over the campus Wi-Fi so that students can use their own phones; grow the Pidgin lexicon from real questions, test a multilingual embedding model and add Igbo; re-rank the closest matches with a more precise model to separate near-identical entries; connect the chatbot, with proper authentication, to the student portal for personal queries; offer the knowledge base through WhatsApp or SMS; and automatically flag answers that refer to past sessions or dates.
