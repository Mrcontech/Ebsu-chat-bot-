# CHAPTER FIVE: SYSTEM TESTING, RESULTS AND DISCUSSION

This chapter reports how the implemented system was tested and evaluated. It covers the testing strategy; the system tests and their results; the design of the accuracy evaluation; the evaluation results, with an analysis of errors; the plan for the user evaluation; and a discussion of the findings against the objectives of the study.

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

**Objective 1 (knowledge base).** The source-cited knowledge base of 106 answers drawn from 47 official pages gave perfect results on five topics: examinations and results, school fees, postgraduate, registration and transcripts. The weakest topics were those for which the university publishes little, such as hostels. As the DeLone and McLean (2003) model suggests, content quality matters as much as the algorithm.

**Objective 2 (forgiving matching and honest fallback).** The best match was correct for 82.5% of answerable questions, and within the top three for 95.8%. Only 2.8% of answerable questions fell back unnecessarily, and 70.0% of out-of-scope questions were referred to an office instead of being answered wrongly. Each part of the design contributed:
- sentence embeddings matched meaning best;
- character n-grams and the other-institution rule improved rejection of out-of-scope questions;
- normalisation raised the share answered correctly from 75.0% to 80.7%.

Pidgin (71.4%) remained harder than plain English (81.8%), as the NLP literature on Pidgin anticipated (Ogueji & Ahia, 2019; Oyewusi et al., 2020).

**Objective 3 (interfaces).** All twelve functional test cases and eighteen automated tests passed. Test case 11 showed that staff can turn an unanswered question into an answer in one action, without programming. Stakeholders consulted by Suleiman et al. (2024) identified this capability as essential.

**Objective 4 (evaluation).** The full system handled 78.0% of the 282 held-out questions correctly, against 61.7% for keyword search: 46 more questions. The threshold chosen on the development set was within half a percentage point of the best threshold found on the test set. Higher figures in the literature, such as F1 of 0.99 (Peyton & Unnikrishnan, 2023), come from in-scope, standard-English test questions and are not directly comparable.

**Objective 5 (offline operation).** With all outside connections blocked, every page loaded and the chatbot answered correctly in a median of 5.8 ms, unlike the cloud-based systems reviewed (Gbenga et al., 2020; Adesina, 2021).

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
Table 4.4 => Table 5.3
Table 4.5 => Table 5.4
Table 4.6 => Table 5.5
Table 4.7 => Table 5.6
Table 4.9 => Table 5.7
re:^!\[Figure 4\.1:[^\n]*\n =>
re:^!\[Figure 4\.3:[^\n]*\n =>
re:^!\[Figure 4\.4:[^\n]*\n =>
re:^!\[Figure 4\.2:[^\n]*\n =>
Table 4.5 and Figure 4.2 compare => Table 4.5 compares
Table 4.4 and Figure 4.1 give the results. => Table 4.4 gives the results.
Figure 4.6 => Figure 5.1
Figure 4.5 => Figure 5.2
(Section 5.3) => (Section 6.4)
-->
