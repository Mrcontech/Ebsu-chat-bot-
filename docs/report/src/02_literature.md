# CHAPTER TWO: LITERATURE REVIEW

This chapter reviews the literature that underpins the study under three headings. The conceptual framework explains the concepts and techniques on which the chatbot is built. The theoretical framework presents the theories that guide its design and evaluation. The empirical review examines studies that have built and evaluated similar systems, and the chapter closes by identifying the gap that this study fills.

## 2.1 Conceptual Framework

### 2.1.1 The concept of a chatbot

A chatbot (also called a conversational agent, virtual assistant or dialogue system) is a computer program that converses with human users in natural language, by text or by voice, in order to answer questions, give information or carry out tasks (Adamopoulou & Moussiades, 2020a). The idea of judging a machine by its conversation goes back to Turing (1950), who replaced the question "Can machines think?" with an imitation game in which a judge tries to tell a machine's typed replies apart from a person's. Weizenbaum's (1966) ELIZA was the first widely known chatbot. It matched keywords in the user's input to decomposition rules and built replies from reassembly rules held in a separate "script". Although ELIZA understood nothing, many users attributed understanding to it, which showed how readily people engage with conversational software.

ELIZA also established a design principle that remains important for enquiry chatbots: the conversational content should be kept separate from the program that uses it. When content is stored as data rather than code, the people who own the information can change it without a programmer. The chatbot in this study follows that principle. Every answer is a record in a knowledge base, and the program only decides which record best fits a question.

Through the 1990s and 2000s, pattern-matching chatbots written in the Artificial Intelligence Markup Language (AIML), such as ALICE, were applied to education, information retrieval, business and e-commerce (Abu Shawar & Atwell, 2007). Abu Shawar and Atwell argued that the useful measure of a chatbot is not whether it can pass for a human but whether it helps users reach information. That view has guided most later work on enquiry chatbots, including this one.

### 2.1.2 Classification of chatbots

Adamopoulou and Moussiades (2020a) classify chatbots along several dimensions.

**By knowledge domain**, a chatbot is either:
- open-domain, able to talk about anything;
- closed-domain, limited to one area of knowledge.

**By the service provided**, it is interpersonal (giving information or completing a task for the user), intrapersonal (acting as a companion) or inter-agent (communicating with other software).

**By goal**, it is informative, conversational or task-based.

**By how it produces responses**, it is rule-based, retrieval-based or generative.

**By the amount of human involvement**, it is fully automated or human-mediated.

In these terms, the system developed in this study is:
- closed-domain, covering EBSU only;
- interpersonal and informative;
- retrieval-based;
- fully automated in answering, with a human-mediated loop for questions it cannot answer.

This classification matters because it sets the standard for success. A closed-domain informative chatbot succeeds when it gives a correct, current answer, or honestly hands the user over to someone who can. Holding a long or entertaining conversation is not the goal.

### 2.1.3 Student enquiry services in universities

Student enquiry services are the channels through which a university answers questions from prospective students, current students, parents and the public. Examples include admission requirements and procedures, fees and payment, registration, courses, examinations, transcripts, accommodation and whom to contact.

In Nigerian universities these services are traditionally delivered through:
- the institution's website and portals;
- notice boards and printed handbooks;
- the offices that own each process, such as the Admission Unit, Bursary, Registry and ICT unit;
- telephone and e-mail;
- increasingly, informal channels such as social media groups.

Two characteristics of enquiry demand make it suitable for automation. First, a large share of questions is routine and repeated every session: the screening fee, cut-off marks, how to print an admission letter, how to pay acceptance fees. Second, demand is concentrated in short periods, such as the admission and registration windows, when offices are busiest. A system that answers routine questions consistently, at any hour, frees staff for cases that need human judgement. It also lets students who live far from campus get answers without travelling. The reviews discussed in Section 2.3 report that answering routine administrative questions is one of the most common uses of chatbots in education (Okonkwo & Ade-Ibijola, 2021; Wollny et al., 2021).

### 2.1.4 Natural language processing and text normalisation

Natural language processing (NLP) is the branch of artificial intelligence concerned with enabling computers to analyse, represent and produce human language. A full NLP pipeline may involve tokenisation, part-of-speech tagging, parsing, named-entity recognition and semantic interpretation. An enquiry chatbot needs only a small part of this. It must clean the user's text, represent it in a form a computer can compare, and decide which stored question it most resembles.

Text normalisation is the step that converts informal or noisy input into a standard form before it is compared. It includes:
- lower-casing and removing punctuation;
- expanding abbreviations ("pls" to "please", "admsn" to "admission");
- mapping dialect or slang words to standard ones ("wetin" to "what");
- correcting misspellings.

Normalisation is especially important for user-generated text such as SMS messages and social media posts, where spelling is inconsistent and abbreviations are common. In this study, normalisation is rule-based and transparent: a lexicon of Pidgin and SMS forms, followed by spelling correction against the chatbot's own vocabulary. It is not a trained model. Staff can inspect and extend it, and the chatbot shows students how it read their question.

### 2.1.5 Information retrieval and the vector space model

Information retrieval (IR) is the task of finding, within a large collection, the items that satisfy a user's information need (Manning et al., 2008). A retrieval-based chatbot treats each stored question as a small document and each student question as a query. Answering then becomes a retrieval problem: find the stored question most similar to the query, and return its answer.

In the vector space model, which is the dominant model in IR, every document and query is represented as a vector of term weights in a space with one dimension per term. Relevance is estimated by the angle between the query vector and each document vector.

The most widely used weighting scheme is term frequency-inverse document frequency (TF-IDF):
- a term's weight rises with the number of times it appears in the document (term frequency);
- it falls with the number of documents that contain it (inverse document frequency).

Common words such as "the" and "is" therefore count for little, while distinctive words such as "acceptance" or "transcript" count for much (Salton & Buckley, 1988; Manning et al., 2008). BM25 refines this idea within a probabilistic framework and is a standard baseline in modern retrieval (Robertson & Zaragoza, 2009).

Word-based sparse methods share one weakness: two texts match only if they share the same words. A paraphrase ("How many days do I have to accept the offer?" against "How long do I have to accept my admission on CAPS?") or a misspelling ("admision") may share few or no words with the stored question that answers it. The next two concepts address these two failures.

### 2.1.6 Character n-grams

A character n-gram is a sequence of n consecutive characters within a word. For example, "admission" contains the 3-grams "adm", "dmi", "mis", "iss", "ssi", "sio" and "ion". Representing text by its character n-grams rather than whole words makes matching tolerant of spelling variation: the misspelling "admision" still shares most of its n-grams with "admission".

Cavnar and Trenkle (1994) used n-gram frequency profiles for robust text categorisation of noisy documents. Bojanowski et al. (2017) enriched word vectors with subword n-gram information, so that rare and misspelt words still receive useful representations.

In this study, TF-IDF vectors over character n-grams of three to five characters provide a "spelling similarity" between a student's question and each stored question. This complements the meaning similarity described next.

### 2.1.7 Word embeddings, Transformers and sentence embeddings

An embedding is a dense vector of real numbers that represents a word or a sentence so that items with similar meanings lie close together. Unlike sparse TF-IDF vectors, embeddings are learned from large text collections, and they capture relationships such as synonymy: "fee" and "charge", or "admitted" and "offered admission", end up near each other even though they share no letters.

The Transformer architecture models a sentence by letting each word attend to every other word, so that each word's representation reflects its context (Vaswani et al., 2017). BERT pre-trained a deep bidirectional Transformer on large text collections and set new standards on many language-understanding tasks (Devlin et al., 2018). However, comparing two sentences with BERT requires passing both through the network together, which is too slow for comparing one question against hundreds of stored questions.

Sentence-BERT solved this by fine-tuning BERT-style networks in a siamese arrangement, so that each sentence is mapped independently to one vector. Similar sentences then have a high cosine similarity (Reimers & Gurevych, 2019). The vectors of all stored questions can be computed once, and a new question is compared with all of them in milliseconds.

MiniLM compresses large Transformers into much smaller models through knowledge distillation, with little loss of quality (Wang et al., 2020). The all-MiniLM-L6-v2 model used in this study belongs to this family. It has six Transformer layers, produces a 384-dimensional vector per sentence, and runs quickly on an ordinary laptop processor without a graphics card. This makes it suitable for an offline system.

### 2.1.8 Similarity measures and the hybrid score

Cosine similarity measures how closely two vectors point in the same direction:

::: {custom-style="Equation"}
cos(*a*, *b*) = (*a* · *b*) / (‖*a*‖ ‖*b*‖)          (2.1)
:::

It ranges from −1 to 1. Because it ignores vector length, a short question and a longer stored question can still be judged similar. In this study, cosine similarity is computed twice for every stored wording: once between sentence embeddings (meaning) and once between character n-gram vectors (spelling). The two values are blended into a hybrid score, and an entry's score is the score of its best-matching wording.

Combining a dense (embedding) and a sparse (lexical) signal is common in modern retrieval, because each recovers matches the other misses. Embeddings handle paraphrase, while lexical matching handles exact terms, names and misspellings the embedding model has never seen.

### 2.1.9 Confidence thresholds and out-of-scope questions

A closed-domain chatbot will be asked many questions it was not built to answer: questions about other universities, about unpublished information, or about unrelated topics. Larson et al. (2019) showed that task-oriented dialogue systems must recognise such out-of-scope queries. They released an evaluation dataset with 150 supported intents plus out-of-scope queries, and found that classifiers that perform well on in-scope queries often fail to detect out-of-scope ones.

A simple and widely used approach is to threshold the system's confidence: if the best score falls below a chosen value, the input is treated as unknown (Hendrycks & Gimpel, 2017). For a retrieval chatbot, the confidence is the similarity score of the best match. Choosing the threshold is a trade-off:
- a low threshold answers more questions but gives more wrong answers;
- a high threshold avoids wrong answers but refuses more answerable questions.

The threshold must be chosen on data separate from the final test set, or the reported accuracy will be optimistic.

### 2.1.10 Nigerian Pidgin and informal student writing

Nigerian Pidgin is an English-lexified contact language spoken across Nigeria by people of different ethnic groups, and it is widely used in informal writing online. Research in NLP has begun to address it:
- code-switching between English and Pidgin in Nigerian online discussions (Ndubuisi-Obi et al., 2019);
- unsupervised machine translation between West African Pidgin and English (Ogueji & Ahia, 2019);
- sentiment resources for Nigerian Pidgin and other Nigerian languages (Oyewusi et al., 2020; Muhammad et al., 2022).

A consistent finding of this work is that models trained on standard English handle Pidgin poorly. Students' written enquiries also contain SMS abbreviations ("hw", "chk", "4") and typing errors. A chatbot for Nigerian students must therefore be forgiving of all three forms of variation. Large Pidgin translation models are beyond the hardware and offline requirements of this project. This study instead uses a lighter approach: a lexicon that maps the most common Pidgin and SMS forms to standard English, combined with spelling correction and character n-gram matching.

### 2.1.11 Chatbot architectures

Adamopoulou and Moussiades (2020a) distinguish two broad implementation approaches, pattern matching and machine learning. In practice, the chatbots reported for universities fall into five families, compared in Table 2.1.

Table: Table 2.1: Comparison of chatbot architectures

| Approach | How it answers | Strengths | Weaknesses | Examples |
|---|---|---|---|---|
| Rule-based (pattern matching, AIML) | Hand-written patterns trigger prepared replies | Transparent; cheap; predictable | Brittle: every phrasing, typo and Pidgin form must be anticipated | ELIZA (Weizenbaum, 1966); ALICE-style bots (Abu Shawar & Atwell, 2007) |
| Intent classification | A trained classifier maps the message to one of a fixed set of intents, each with a reply | Handles paraphrase better than rules | Needs labelled examples for every intent; retraining when content changes | FIT-EBot (Hien et al., 2018); EASElective (Ho et al., 2018); Rasa (Bocklisch et al., 2017) |
| Knowledge/ontology-based | Questions are mapped onto a structured model of the domain | Structured, precise answers | The ontology is costly to build and maintain | Clarizia et al. (2018) |
| Retrieval-based | The question is compared with stored questions; the answer of the closest one is returned | Answers are curated and traceable; updating means editing data, not retraining | Cannot answer beyond the knowledge base; needs a threshold for fallback | Ranoliya et al. (2017); this study |
| Generative (LLM, RAG) | A language model writes a new answer, possibly conditioned on retrieved documents | Fluent; handles open-ended questions | May state things its sources do not support; usually needs internet or costly hardware; harder to verify | Lewis et al. (2020) |

**Rule-based systems** remain common in student projects because they are easy to build, but the number of patterns grows quickly when users write informally.

**Intent classifiers** learn from examples. However, each new piece of information requires new labelled examples and retraining, often on a hosted platform.

**Generative models**, such as retrieval-augmented generation (Lewis et al., 2020), write fluent answers. However, for facts such as fees, cut-off marks and deadlines, a fluent answer that is wrong does more harm than no answer.

**Retrieval of curated answers** keeps every reply traceable to a person-checked source, at the cost of answering only what the knowledge base contains. That trade-off suits an official enquiry service, and it is the architecture adopted in this study.

### 2.1.12 Conceptual model of the study

Figure 2.1 brings the concepts above together into the conceptual model of the study, which has three stages.

**Inputs.** There are three:
- a student's enquiry, in English, Pidgin, SMS shorthand or with typos;
- official EBSU information, curated into a knowledge base with sources;
- staff knowledge, which keeps the knowledge base current.

**Process.** The chatbot works in four steps:
1. it normalises the enquiry;
2. it measures its meaning similarity to every stored wording, using sentence embeddings;
3. it measures its spelling similarity, using character n-grams;
4. it combines the two into a hybrid score and compares that score with a confidence threshold.

**Outputs.** There are three:
- a sourced answer when the score is high enough;
- an office referral when it is not;
- a chat log and review queue.

The review queue feeds back into the knowledge base, so that the system grows from the questions students actually ask. The outcomes of interest are the accuracy of the answers, measured on held-out questions, and the students' perceived usefulness, ease of use and acceptance of the system.

![Figure 2.1: Conceptual framework of the study](figures/fig_conceptual_framework.png){width=6in}

## 2.2 Theoretical Framework

This study is anchored on three theories: the vector space model of information retrieval, which underlies the matching method; the Technology Acceptance Model, which guided the design of the interface and the user evaluation; and the DeLone and McLean model of information systems success, which frames how the system's quality is judged.

### 2.2.1 The vector space model of information retrieval

The vector space model holds that documents and queries can be represented as vectors in a common space. On this view, the relevance of a document to a query is a function of how close their vectors are (Salton & Buckley, 1988; Manning et al., 2008). The theory makes two assumptions that this study relies on:
- the meaning of a question can be captured adequately by a vector;
- questions that are close in that space ask for the same information.

This study applies the model with two kinds of vectors, dense sentence embeddings and sparse character n-gram vectors. The evaluation in Chapter Five tests how far the second assumption holds for EBSU questions. It holds for most questions, but breaks down for entries that differ by a single detail, such as cut-off marks for different courses.

### 2.2.2 Technology Acceptance Model

The Technology Acceptance Model (TAM) proposes that a person's intention to use an information system is determined mainly by two beliefs (Davis, 1989):
- **perceived usefulness**, the degree to which the person believes that using the system would improve their performance;
- **perceived ease of use**, the degree to which they believe it would be free of effort.

Perceived ease of use also influences perceived usefulness, and both shape attitude and actual use.

TAM guided this study in two ways. In design, it argued for:
- short answers that state their source, to make them useful and trustworthy;
- an interface that needs no instructions, with suggested questions and plain language, to make it easy to use.

In evaluation, the student questionnaire (Appendix D) measures perceived usefulness and ease of use directly, alongside the System Usability Scale (Brooke, 1996).

### 2.2.3 DeLone and McLean model of information systems success

DeLone and McLean (2003) proposed that the success of an information system should be judged along six interrelated dimensions:
- system quality;
- information quality;
- service quality;
- use or intention to use;
- user satisfaction;
- net benefits.

The model is useful for an enquiry chatbot because it separates the quality of the software from the quality of the information it delivers. A chatbot with an excellent matching algorithm still fails its users if its answers are out of date.

The study maps these dimensions as follows:
- **System quality** is measured by response time, offline operation and matching accuracy.
- **Information quality** is addressed by restricting the knowledge base to official sources, recording the source and date of every answer, and listing missing and conflicting information.
- **Service quality** is addressed by the fallback to the right office and the staff review queue.
- **Use and user satisfaction** are measured by the student questionnaire.

## 2.3 Empirical Review

This section reviews studies that built and evaluated chatbots for students and universities, and the systematic reviews that summarise the field. For each study, it notes the setting, the approach, the method of evaluation and the findings, and their relevance to the present work. Table 2.2 summarises the review.

### 2.3.1 Systematic reviews of chatbots in education

Okonkwo and Ade-Ibijola (2021) carried out a systematic review of 53 articles on chatbot applications in education. They described the areas in which chatbots have been used, the benefits reported (such as quick access to information and support for large numbers of students) and the challenges, and proposed areas for future research. Their review, from the University of Johannesburg, is one of the few in the field with African authorship.

Wollny et al. (2021) screened 2,678 publications and analysed 74 studies on chatbots in education. They classified the studies by application area, pedagogical role, mentoring and adaptation, and concluded that the field had not yet arrived at mature practice. They identified as a key open challenge the need to align the evaluation of each chatbot with the objectives of its implementation. This finding directly shaped the evaluation in this study: because the objective is to answer enquiries correctly and refer students when unsure, the evaluation measures answer accuracy and fallback behaviour on held-out questions.

Hwang and Chang (2023) reviewed chatbot studies published in Social Sciences Citation Index journals. They found that most studies used quantitative designs, but judged the field to be at an early stage, with few studies of effective learning designs or strategies.

### 2.3.2 Studies of university enquiry and advisory chatbots

**Studies outside Africa.**

Ranoliya, Raghuwanshi and Singh (2017) developed a chatbot for university-related frequently asked questions in India. Greetings and general questions were answered with AIML patterns. Questions about university services were answered with Latent Semantic Analysis, which compares a query with stored questions in a reduced semantic space and returns the answer of the closest one. The study is the closest precedent for the present work, because it answers by similarity to a stored FAQ set rather than by classifying intents. As published, it does not address informal or non-standard English, does not cite sources for its answers, and does not report how the system behaves on questions outside its FAQ set.

Ho, Lee, Lo and Lui (2018) presented EASElective, a chatbot that helps college students in Hong Kong choose elective courses. The system combined intent detection, conversation management, dialogue design, analysis of student opinions and course-information management, and the authors reported a perceived-usefulness study with students. Because it is intent-based, adding new information requires new labelled examples.

Hien et al. (2018) built FIT-EBot in Vietnam to reply automatically to students' questions about university services on behalf of academic staff. It used text classification to identify the type of question and named-entity recognition to pick out details such as course names. The authors presented it as a way to improve services and reduce staff workload, which is also an aim of the present study. Its classifier, however, needs training data for every question type.

Dibitonto, Leszczynska, Tazzi and Medaglia (2018) designed LiSA, a campus virtual assistant to help students in Italy with university life. Before building it, they surveyed students through a chatbot. The survey asked which information suits a chatbot, how its personality affects the user experience and how much intelligence it needs. They found that students wanted practical information about services and procedures, which supports the choice of topics in the present knowledge base.

Clarizia, Colace, Lombardi, Pascale and Santaniello (2018) built an education-support chatbot in Italy that used natural language processing with domain ontologies to detect and answer students' questions, and tested it in an experimental campaign. Ontology-based answers are precise, but the ontology must be built and maintained by specialists. This is a burden the present study avoids by storing answers as plain question-and-answer pairs.

Goel and Polepeddi (2018) described Jill Watson, a virtual teaching assistant that answered routine student questions in the forum of Georgia Tech's online Knowledge-Based AI course. Their motivation was the cost of giving large online classes enough human teaching support. The project showed that routine student questions can be answered automatically at scale, though in a course rather than an institutional enquiry setting.

Santoso et al. (2018) developed DINA, a chatbot for university admission services at Universitas Dian Nuswantoro in Indonesia, with 166 intents. In their evaluation, eight of ten randomly sampled questions were answered correctly. The test sample was too small to support firm conclusions, which illustrates the weak evaluation practice noted by Wollny et al. (2021).

Nguyen, Le, Hoang and Nguyen (2021) built NEU-chatbot for admission enquiries at the National Economics University, Vietnam, using the Rasa framework with more than 50 intents and about 1,500 training examples, and deployed it on the university's Facebook page. Intent classification accuracy on their test set was 97.1%. In three months of live use the chatbot received more than 50,000 questions, of which 90.29% were judged to be answered appropriately. The study shows the demand for admission chatbots and the value of measuring real use, but its intent-based design needed many labelled examples per intent.

Windiatmoko, Hidayatullah and Rahmadi (2021) developed a Facebook Messenger chatbot for university enquiries at Universitas Islam Indonesia using Rasa with a deep-learning (LSTM) model. They described the work as a first-stage development built on simulated data, and reported no quantitative results.

Bilquise, Ibrahim and Shaalan (2022) built a bilingual English-Arabic chatbot for academic advising in the United Arab Emirates and tested it with students' real-time input. Bilingual input is a useful parallel to the English-Pidgin mix that EBSU students use.

In a follow-up study, Bilquise, Ibrahim and Salhieh (2024) surveyed 207 students at two universities in the UAE about their acceptance of an advising chatbot, using a model built from TAM and related acceptance theories. Contrary to expectation, perceived usefulness, autonomy and trust did not significantly influence acceptance in their sample. This suggests that acceptance should be measured, not assumed, which the present study plans to do.

Peyton and Unnikrishnan (2023) compared the sentence-embedding model Sentence-BERT with two commercial chatbot platforms, Google Dialogflow and Microsoft QnA Maker, for answering online students' FAQs at Atlantic Technological University, Ireland. With 10 intents, 284 training phrases and 85 test phrases, Sentence-BERT achieved an F1 score of 0.99, against 0.96 for Dialogflow and 0.95 for QnA Maker. This is the study whose method is closest to the present one. It shows that sentence embeddings can match or beat commercial platforms for student FAQs without a cloud service. However, its dataset was small and in standard English only, and it did not evaluate behaviour on out-of-scope questions.

Attigeri, Agrawal and Kolekar (2024) developed and compared several NLP models, including fine-tuned Transformer models, for a technical university's information chatbot for prospective students in India. Their work confirms the trend towards Transformer-based models for university information chatbots.

Chen, Zou, Xie, Lou and Pang (2024) built a university-admission chatbot using a large language model with retrieval-augmented generation over admission question-and-answer pairs. They reported an average accuracy of 89.5%, against 41.4% for ChatGPT-3.5 answering without retrieval, and generally positive user reviews. The large gap shows that a general-purpose generative model is unreliable for institution-specific facts unless it is grounded in curated content. That supports the decision in this study to return curated answers directly. The approach still depends on a costly language model and an internet connection.

**Studies in Nigeria and Africa.**

Gbenga, Okedigba and Oluwatobi (2020) developed a chatbot to give rapid responses to admission enquiries at Bowen University, Iwo, Nigeria, using IBM Watson Assistant. Tested with the Botium automated testing tool, it passed 212 of 221 test cases (95.9%). The study shows the demand for admission chatbots in Nigerian universities. However, the result is a test-case pass rate on a proprietary cloud service, not accuracy on real student questions, and informal or Pidgin input was not addressed.

Adesina (2021) designed iNOUN, a web chatbot for academic enquiries at the National Open University of Nigeria (NOUN), built on Google Dialogflow and accepting text and voice input. Usability was evaluated with think-aloud testing and the System Usability Scale. The reported usability placed it above the commonly used average. The study supports the use of SUS in the present work, but it relied on a cloud intent service and did not measure answer accuracy or fallback behaviour.

Jimoh, Adebayo, Akinfenwa and Abimbola (2022) developed a cloud-based student information chatbot for a Nigerian university. They first collected and categorised frequently asked questions from the Student Affairs unit, the Admission Office and the ICT centre, then modelled the system in UML before implementing it on the university website. Their approach to gathering questions from the offices that own the information is similar to the present study's. However, no quantitative evaluation was reported, and the system required internet access.

Ndunagu, Ezeanya, Onuorah, Onyeakazi and Ukwandu (2025) developed an AI chatbot with a Flask web interface to replace NOUN's manually operated e-ticketing support system for distance-learning students. In a survey, 370 of 579 respondents (64%) rated the chatbot "extremely helpful". The evidence is self-reported helpfulness rather than measured answer accuracy.

Olasunkanmi and Adesina (2025) built an AI-powered chatbot in Python with Flask and NLP techniques for student enquiries at a Nigerian polytechnic, where enquiries had been handled manually. They worked with a set of 120 sample student enquiries. The small dataset and limited evaluation detail leave open how well such systems handle the variety of real student writing.

Suleiman, Akanbi, Ibrahim and Emeruem (2024) studied stakeholders' views of AI chatbots for student support at Al-Hikmah University, Ilorin, Nigeria. They interviewed 46 administrators, lecturers, IT staff and students, and held student focus groups. Stakeholders expected chatbots to streamline administrative work and improve the student experience. They were concerned about institutional readiness and infrastructure, and called for training and the involvement of stakeholders. These concerns support two features of the present design: offline operation on existing hardware, and a staff console that needs no programming.

In Ethiopia, Hailu, Gebrerufael and Welay (2024) built a deep-learning chatbot that answers university FAQs in Amharic. Its deep neural network reached 91.55% accuracy, and it was compared with support vector machine and naive Bayes classifiers. The work shows that local-language support is valued and achievable. It was published as a preprint with a small user survey of 15 participants.

In South Africa, Essop, Singh and Wing (2023) developed a questionnaire for evaluating university FAQ administration chatbots, as part of work on a student-support FAQ chatbot built with Google Dialogflow. Their emphasis on structured usability evaluation informed the design of the questionnaire in Appendix D.

Essel, Vlachopoulos, Tachie-Menson, Johnson and Baah (2022) studied the effect of a chatbot virtual teaching assistant on students' learning in Ghanaian higher education. This provides West African evidence that students engage with chatbots, though in a teaching role rather than for administrative enquiries.

### 2.3.3 Summary of the empirical review

Table: Table 2.2: Summary of the empirical review

| Author(s) and year | Setting | Approach | Evaluation and findings | Gap relative to this study |
|---|---|---|---|---|
| Ranoliya et al. (2017) | University FAQs, India | AIML + Latent Semantic Analysis over a stored FAQ set | Demonstration of FAQ answering | No source citation, no informal-language handling, no out-of-scope evaluation |
| Ho et al. (2018) | Elective advising, Hong Kong | Intent detection and dialogue management | Perceived-usefulness study | Needs labelled intents; no accuracy on held-out questions |
| Hien et al. (2018) | University services, Vietnam | Text classification + named-entity recognition | Presented as reducing staff workload | Classifier needs training data per question type |
| Dibitonto et al. (2018) | Campus assistant, Italy | Design study; survey delivered by chatbot | Students want practical service information | No system accuracy reported |
| Clarizia et al. (2018) | Education support, Italy | NLP + domain ontologies | Experimental campaign | Ontology costly for staff to maintain |
| Goel and Polepeddi (2018) | Online course forum, USA | Virtual teaching assistant | Answered routine questions at scale | Course, not institutional enquiries |
| Santoso et al. (2018) | Admissions, Indonesia | 166-intent conversational agent | 8 of 10 sampled questions correct | Very small test sample |
| Gbenga et al. (2020) | Admissions, Bowen University, Nigeria | IBM Watson Assistant | 95.9% of 221 automated test cases passed | Proprietary cloud service; not tested on real or informal questions |
| Adesina (2021) | Academic enquiries, NOUN, Nigeria | Dialogflow web chatbot, text and voice | SUS usability above average | Cloud dependency; no accuracy or fallback measure |
| Nguyen et al. (2021) | Admissions, Vietnam | Rasa intent classification, >50 intents | 97.1% intent accuracy; 90.29% of >50,000 live questions answered appropriately | Many labelled examples per intent |
| Windiatmoko et al. (2021) | University enquiries, Indonesia | Rasa with LSTM on Messenger | First-stage development; no metrics | Simulated data |
| Jimoh et al. (2022) | Student information, Nigerian university | Cloud chatbot from office FAQs, UML-modelled | No quantitative results reported | No evaluation; needs internet |
| Bilquise et al. (2022) | Academic advising, UAE | Bilingual English-Arabic chatbot | Tested with real student input | Language pair differs from English-Pidgin |
| Essel et al. (2022) | Teaching assistant, Ghana | Chatbot virtual teaching assistant | Impact on learning studied | Teaching, not enquiries |
| Peyton and Unnikrishnan (2023) | Online student FAQs, Ireland | Sentence-BERT vs Dialogflow and QnA Maker | F1 0.99 (SBERT), 0.96, 0.95 on 85 test phrases | Small English-only set; no out-of-scope test |
| Essop et al. (2023) | Student support FAQ, South Africa | Dialogflow FAQ chatbot; evaluation questionnaire | Structured usability evaluation | Usability focus, not matching accuracy |
| Attigeri et al. (2024) | University information, India | Comparison of NLP and Transformer models | Comparative analysis of models | Supervised models need labelled training data |
| Bilquise et al. (2024) | Advising, two UAE universities | Acceptance survey (TAM-based), 207 students | Usefulness and trust not significant for acceptance | No system performance data |
| Chen et al. (2024) | University admission | LLM with retrieval-augmented generation | 89.5% accuracy vs 41.4% for ChatGPT-3.5 alone | Costly LLM; internet; risk of unsupported statements |
| Hailu et al. (2024) | University FAQs in Amharic, Ethiopia | Deep neural network intent classifier | 91.55% accuracy; 15-user survey | Preprint; small user sample |
| Suleiman et al. (2024) | Al-Hikmah University, Nigeria | Qualitative stakeholder study (46 interviews) | Expect efficiency; worry about readiness and infrastructure | No system built |
| Ndunagu et al. (2025) | Student support, NOUN, Nigeria | AI chatbot with Flask interface | 64% of 579 respondents rated it extremely helpful | Self-reported only |
| Olasunkanmi and Adesina (2025) | Student enquiries, Nigerian polytechnic | Python/Flask NLP chatbot | 120 sample enquiries | Small dataset; limited evaluation detail |
| **This study** | **Student enquiries, EBSU, Nigeria** | **Retrieval: sentence embeddings + character n-grams, Pidgin/SMS normalisation, threshold fallback, source-cited answers, offline** | **282 held-out questions: 82.5% top-1, 70.0% out-of-scope declined, 78.0% overall vs 61.7% keyword search** | |

## 2.4 Summary of the Literature Review and the Research Gap

The conceptual review showed three things:
- a closed-domain, informative chatbot is judged by whether it gives correct, current answers or hands the user over honestly;
- retrieval over a curated knowledge base is the most accountable architecture for official information;
- sentence embeddings combined with character n-grams and text normalisation can match paraphrased, misspelt and Pidgin questions on modest hardware.

The theoretical review grounded the matching method in the vector space model, and the design and evaluation in the Technology Acceptance Model and the DeLone and McLean model.

The empirical review showed that chatbots for students have been built with rule-based, intent-based, ontology-based and retrieval approaches, and that they are generally well received. However, five gaps remain:

1. Most systems depend on intents, patterns or ontologies that need specialist effort to extend. Few let administrative staff grow the knowledge base from unanswered questions.
2. Evaluations are mostly user surveys or accuracy on in-scope questions only. Few measure how the system behaves on questions it cannot answer, or compare it with a simple keyword search.
3. Few systems state the source of each answer, which matters for official information such as fees and deadlines.
4. None of the systems reviewed was designed for the mix of English, Nigerian Pidgin, SMS abbreviations and typing errors in Nigerian students' writing.
5. None of the systems reviewed was designed to run fully offline on a single computer.

This study fills these gaps for Ebonyi State University. It builds a retrieval-based chatbot over a source-cited knowledge base of official EBSU information, handles Pidgin, abbreviations and typos, refers students to the right office when unsure, runs offline, and is evaluated on held-out questions for both answer accuracy and out-of-scope rejection, against simpler baselines.
