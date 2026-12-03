# CHAPTER FIVE: SYSTEM TESTING, RESULTS AND DISCUSSION

This chapter reports how the implemented system was tested and evaluated. It covers:
- the testing strategy;
- the system tests and their results;
- the design of the accuracy evaluation;
- the evaluation results, with an analysis of errors;
- the plan for the user evaluation;
- a discussion of the findings against the objectives of the study.

## 5.1 Testing Strategy

The system was tested at five levels, each answering a different question.

1. **Unit testing.** Do the individual modules behave correctly? Automated tests check the normaliser's handling of Pidgin, SMS abbreviations, spelling and digits.
2. **Integration testing.** Do the modules work together through the API? Automated tests send questions and staff actions to the running API, using a temporary database, and check the replies.
3. **Functional (system) testing.** Does the finished system meet the functional requirements in Table 3.4? Test cases were run against the finished system and the actual results recorded (Table 5.1).
4. **Accuracy evaluation.** How often does the chatbot give the right answer, and how well does it decline questions it cannot answer? This was measured on a held-out set of 282 student-style questions and compared with simpler approaches.
5. **User acceptance testing.** Do students find the system useful and easy to use? A questionnaire based on the System Usability Scale is provided for this (Section 5.5).

## 5.2 System Testing

{{between:## 4.5 System Testing|## 4.6 Evaluation Results}}

## 5.3 Evaluation Design

{{between:## 3.11 Evaluation Design|### 3.11.4 User evaluation}}

## 5.4 Evaluation Results

{{between:## 4.6 Evaluation Results|## 4.7 Screenshots of the System}}

## 5.5 User Evaluation

{{between:## 4.8 User Evaluation|## 4.9 Discussion}}

## 5.6 Discussion of Findings

The findings are discussed below against each objective of the study (Section 1.3).

**Objective 1: a curated, source-cited knowledge base.**
- The knowledge base was built from official EBSU pages only: 106 answers, 384 wordings and 47 cited pages.
- Five topics were answered perfectly on the test set: examinations and results, school fees, postgraduate, registration, and transcripts.
- The weakest topics are those for which the university publishes little: hostels had a single entry, and 36 needed facts could not be found at all.

This confirms that the quality of an enquiry chatbot depends as much on its content as on its algorithm, as the DeLone and McLean (2003) model's distinction between information quality and system quality suggests.

**Objective 2: forgiving matching with honest fallback.**
- The hybrid matching found the right entry first for 82.5% of answerable questions, and within the top three for 95.8%.
- With the answer threshold applied, 80.7% of answerable questions were answered correctly. Only 2.8% fell back unnecessarily.
- 70.0% of out-of-scope questions were declined and referred to an office instead of being answered wrongly.
- The comparison with simpler approaches shows that each part of the design contributes:
  - sentence embeddings matched meaning best;
  - character n-grams and the other-institution rule improved the rejection of out-of-scope questions;
  - normalisation raised the share answered correctly from 75.0% to 80.7%.
- Accuracy on Pidgin (71.4%) remained below plain English (81.8%) and SMS-style questions (82.1%). Pidgin sentence structure is the main remaining weakness, as the NLP literature on Pidgin anticipated (Ogueji & Ahia, 2019; Oyewusi et al., 2020).

**Objective 3: student interface and staff console.** All twelve functional test cases passed, and the eighteen automated tests pass. Test case 11 demonstrated the improvement loop. A question that fell back (score 0.49) was added as a wording of the correct answer in one action, after which:
- the same question was answered with a score of 1.00;
- a new variant of the question was answered too.

This shows that staff can extend the chatbot without programming, which the stakeholders consulted by Suleiman et al. (2024) identified as essential.

**Objective 4: evaluation against simpler approaches.** On the same held-out questions:
- the full system handled 78.0% of all questions correctly;
- a keyword search of the kind used on FAQ pages handled 61.7%.

That is 16.3 percentage points, or 46 more questions. The threshold chosen on the development set (0.51) was within half a percentage point of the best threshold found afterwards on the test set, which shows that tuning on separate data generalised.

Compared with the studies reviewed in Chapter Two, the evaluation reports two things most of them do not: behaviour on out-of-scope questions, and comparison with a baseline on the same data. Studies such as Peyton and Unnikrishnan (2023) and Nguyen et al. (2021) report higher accuracies (F1 of 0.99 and 97.1% intent accuracy). However, they used in-scope test questions in standard English, so their figures are not directly comparable with a test set in which a quarter of the questions are out of scope and a fifth are in Pidgin.

**Objective 5: offline, one-command operation.** The offline test loaded all twelve pages with every outside connection blocked. It made 487 local requests and none to the internet, and the chatbot answered correctly. The median response time was 5.8 milliseconds on an ordinary processor. The system therefore meets the requirement to run on a single laptop without internet access, an advantage over the cloud-based systems reviewed (Gbenga et al., 2020; Adesina, 2021; Jimoh et al., 2022).

<!-- renumber:
### 4.5.1 => ### 5.2.1
### 4.5.2 => ### 5.2.2
### 3.11.1 => ### 5.3.1
### 3.11.2 => ### 5.3.2
### 3.11.3 => ### 5.3.3
### 4.6.1 => ### 5.4.1
### 4.6.2 => ### 5.4.2
### 4.6.3 => ### 5.4.3
### 4.6.4 => ### 5.4.4
### 4.6.5 => ### 5.4.5
### 4.6.6 => ### 5.4.6
### 4.6.7 => ### 5.4.7
### 4.6.8 => ### 5.4.8
Table 4.3 => Table 5.1
Table 3.6 => Table 5.2
Table 3.7 => Table 5.3
Table 4.4 => Table 5.4
Table 4.5 => Table 5.5
Table 4.6 => Table 5.6
Table 4.7 => Table 5.7
Table 4.8 => Table 5.8
Table 4.9 => Table 5.9
Figure 4.1 => Figure 5.1
Figure 4.2 => Figure 5.2
Figure 4.3 => Figure 5.3
Figure 4.6 => Figure 5.4
Figure 4.4 => Figure 5.5
Figure 4.5 => Figure 5.6
(Section 5.3) => (Section 6.5)
-->
