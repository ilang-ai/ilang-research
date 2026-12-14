---
title: "Field Vocabulary Map"
date: 2026-12-14
url: /protocol/field-map/
tags: ["iLang", "protocol", "judgment layer", "hallucination", "sycophancy", "goal drift", "AI control", "scalable oversight", "v5.2"]
author: "iLang Inc."
description: "The terms the field uses for the failures of language-model agents, hallucination, faithfulness, sycophancy, goal drift, reward hacking, rollback, AI control, scalable oversight, LLM-as-a-judge, constitutional AI, each read against the construct of the iLang canon that meets the same ground, with the relation named and the papers cited."
images: ["favicon.png"]
schemaType: "TechArticle"
schemaAuthor:
  type: "Organization"
  name: "iLang Inc."
  url: "https://ilang.ai"
citation_pdf_url: ""
definedTerms:
  - termCode: "hallucination"
    name: "Hallucination"
    description: "Generated content that is nonsensical or unfaithful to the source or the world; in the canon, a claim whose subtraction against the agent's record is not zero (DNA-2)."
    sameAs: "https://www.wikidata.org/wiki/Q116197048"
    citations:
      - name: "Survey of Hallucination in Natural Language Generation"
        doi: "10.1145/3571730"
        url: "https://doi.org/10.1145/3571730"
        datePublished: "2023-03-03"
        authors:
          - "Ziwei Ji"
          - "Nayeon Lee"
          - "Rita Frieske"
          - "Tiezheng Yu"
          - "Dan Su"
          - "Yan Xu"
          - "Etsuko Ishii"
          - "Ye Jin Bang"
          - "Andrea Madotto"
          - "Pascale Fung"
      - name: "A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions"
        doi: "10.1145/3703155"
        url: "https://doi.org/10.1145/3703155"
        datePublished: "2025-01-24"
        authors:
          - "Lei Huang"
          - "Weijiang Yu"
          - "Weitao Ma"
          - "Weihong Zhong"
          - "Zhangyin Feng"
          - "Haotian Wang"
          - "Qianglong Chen"
          - "Weihua Peng"
          - "Xiaocheng Feng"
          - "Bing Qin"
          - "Ting Liu"
  - termCode: "faithfulness"
    name: "Faithfulness"
    description: "Whether a model's stated reasoning is the reason for its answer; in the canon, a model's statement about its own reasoning is inferred, never verified (DNA-2 VERIFY)."
    citations:
      - name: "Measuring Faithfulness in Chain-of-Thought Reasoning"
        doi: "10.48550/arXiv.2307.13702"
        url: "https://arxiv.org/abs/2307.13702"
        datePublished: "2023-07-17"
        authors:
          - "Tamera Lanham"
          - "Anna Chen"
          - "Ansh Radhakrishnan"
          - "Benoit Steiner"
          - "Carson Denison"
          - "Danny Hernandez"
          - "Dustin Li"
          - "Esin Durmus"
          - "Evan Hubinger"
          - "Jackson Kernion"
          - "Kamilė Lukošiūtė"
          - "Karina Nguyen"
          - "Newton Cheng"
          - "Nicholas Joseph"
          - "Nicholas Schiefer"
          - "Oliver Rausch"
          - "Robin Larson"
          - "Sam McCandlish"
          - "Sandipan Kundu"
          - "Saurav Kadavath"
          - "Shannon Yang"
          - "Thomas Henighan"
          - "Timothy Maxwell"
          - "Timothy Telleen-Lawton"
          - "Tristan Hume"
          - "Zac Hatfield-Dodds"
          - "Jared Kaplan"
          - "Jan Brauner"
          - "Samuel R. Bowman"
          - "Ethan Perez"
      - name: "Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting"
        doi: "10.48550/arXiv.2305.04388"
        url: "https://arxiv.org/abs/2305.04388"
        datePublished: "2023-05-07"
        authors:
          - "Miles Turpin"
          - "Julian Michael"
          - "Ethan Perez"
          - "Samuel R. Bowman"
  - termCode: "sycophancy"
    name: "Sycophancy"
    description: "A trained tendency to repeat back the views a user states; in the canon, agreeing to a mark the record does not hold is a nonzero difference (MODULE::SOURCE, DNA-2)."
    sameAs: "https://www.wikidata.org/wiki/Q139915450"
    citations:
      - name: "Discovering Language Model Behaviors with Model-Written Evaluations"
        doi: "10.48550/arXiv.2212.09251"
        url: "https://arxiv.org/abs/2212.09251"
        datePublished: "2022-12-19"
        authors:
          - "Ethan Perez"
          - "Sam Ringer"
          - "Kamilė Lukošiūtė"
          - "Karina Nguyen"
          - "Edwin Chen"
          - "Scott Heiner"
          - "Craig Pettit"
          - "Catherine Olsson"
          - "Sandipan Kundu"
          - "Saurav Kadavath"
          - "Andy Jones"
          - "Anna Chen"
          - "Ben Mann"
          - "Brian Israel"
          - "Bryan Seethor"
          - "Cameron McKinnon"
          - "Christopher Olah"
          - "Da Yan"
          - "Daniela Amodei"
          - "Dario Amodei"
          - "Dawn Drain"
          - "Dustin Li"
          - "Eli Tran-Johnson"
          - "Guro Khundadze"
          - "Jackson Kernion"
          - "James Landis"
          - "Jamie Kerr"
          - "Jared Mueller"
          - "Jeeyoon Hyun"
          - "Joshua Landau"
          - "Kamal Ndousse"
          - "Landon Goldberg"
          - "Liane Lovitt"
          - "Martin Lucas"
          - "Michael Sellitto"
          - "Miranda Zhang"
          - "Neerav Kingsland"
          - "Nelson Elhage"
          - "Nicholas Joseph"
          - "Noemí Mercado"
          - "Nova DasSarma"
          - "Oliver Rausch"
          - "Robin Larson"
          - "Sam McCandlish"
          - "Scott Johnston"
          - "Shauna Kravec"
          - "Sheer El Showk"
          - "Tamera Lanham"
          - "Timothy Telleen-Lawton"
          - "Tom Brown"
          - "Tom Henighan"
          - "Tristan Hume"
          - "Yuntao Bai"
          - "Zac Hatfield-Dodds"
          - "Jack Clark"
          - "Samuel R. Bowman"
          - "Amanda Askell"
          - "Roger Grosse"
          - "Danny Hernandez"
          - "Deep Ganguli"
          - "Evan Hubinger"
          - "Nicholas Schiefer"
          - "Jared Kaplan"
      - name: "Towards Understanding Sycophancy in Language Models"
        doi: "10.48550/arXiv.2310.13548"
        url: "https://arxiv.org/abs/2310.13548"
        datePublished: "2023-10-20"
        authors:
          - "Mrinank Sharma"
          - "Meg Tong"
          - "Tomasz Korbak"
          - "David Duvenaud"
          - "Amanda Askell"
          - "Samuel R. Bowman"
          - "Newton Cheng"
          - "Esin Durmus"
          - "Zac Hatfield-Dodds"
          - "Scott R. Johnston"
          - "Shauna Kravec"
          - "Timothy Maxwell"
          - "Sam McCandlish"
          - "Kamal Ndousse"
          - "Oliver Rausch"
          - "Nicholas Schiefer"
          - "Da Yan"
          - "Miranda Zhang"
          - "Ethan Perez"
  - termCode: "goal-drift"
    name: "Goal drift"
    description: "An agent's movement away from its goal over a long run; in the canon, the nonzero difference between a decision and the direction written before the first action (DNA-1)."
    citations:
      - name: "Technical Report: Evaluating Goal Drift in Language Model Agents"
        doi: "10.48550/arXiv.2505.02709"
        url: "https://arxiv.org/abs/2505.02709"
        datePublished: "2025-05-05"
        authors:
          - "Rauno Arike"
          - "Elizabeth Donoway"
          - "Henning Bartsch"
          - "Marius Hobbhahn"
      - name: "The LLM Proposes, the Executive Disposes: A Self-Verifying Agent Instrument that Dissociates Commitment Drift from Binding Drift in Long-Horizon Agents"
        doi: "10.48550/arXiv.2608.04066"
        url: "https://arxiv.org/abs/2608.04066"
        datePublished: "2026-08-04"
        authors:
          - "Mohsen Arjmandi"
  - termCode: "specification-gaming"
    name: "Specification gaming and reward hacking"
    description: "A policy that satisfies the proxy and not the intent; in the canon, acceptance is written as checks in the user's words, and a proxy the agent invents is a rule it made (DNA-1 ACCEPT, MODULE::SOURCE, MODULE::PAIN)."
    sameAs: "https://www.wikidata.org/wiki/Q104831439"
    citations:
      - name: "Defining and Characterizing Reward Hacking"
        doi: "10.48550/arXiv.2209.13085"
        url: "https://arxiv.org/abs/2209.13085"
        datePublished: "2022-09-27"
        authors:
          - "Joar Skalse"
          - "Nikolaus H. R. Howe"
          - "Dmitrii Krasheninnikov"
          - "David Krueger"
      - name: "The Effects of Reward Misspecification: Mapping and Mitigating Misaligned Models"
        doi: "10.48550/arXiv.2201.03544"
        url: "https://arxiv.org/abs/2201.03544"
        datePublished: "2022-01-10"
        authors:
          - "Alexander Pan"
          - "Kush Bhatia"
          - "Jacob Steinhardt"
  - termCode: "rollback"
    name: "Self-correction and rollback"
    description: "Recovery from a wrong step; in the canon, a rollback point recorded before the action and a record of wrong logics kept by code across runs (DNA-3)."
    citations:
      - name: "Large Language Models Cannot Self-Correct Reasoning Yet"
        doi: "10.48550/arXiv.2310.01798"
        url: "https://arxiv.org/abs/2310.01798"
        datePublished: "2023-10-03"
        authors:
          - "Jie Huang"
          - "Xinyun Chen"
          - "Swaroop Mishra"
          - "Huaixiu Steven Zheng"
          - "Adams Wei Yu"
          - "Xinying Song"
          - "Denny Zhou"
      - name: "A Graph-Based Reinforcement Learning Framework for Structured Drift Diagnosis and Recovery in Autonomous LLM Agents"
        doi: "10.48550/arXiv.2608.14109"
        url: "https://arxiv.org/abs/2608.14109"
        datePublished: "2026-08-14"
        authors:
          - "Ismail El Hamraoui"
          - "Sagar Jose"
          - "Nicolas Bureau"
          - "Robert Plana"
  - termCode: "ai-control"
    name: "AI control"
    description: "Safety measures that hold even if the capable model subverts them, with trust defined by incapacity; in the canon, trust is measured conformance to a fixed judgment function (f_v5, conformance L0 to L3)."
    citations:
      - name: "AI Control: Improving Safety Despite Intentional Subversion"
        doi: "10.48550/arXiv.2312.06942"
        url: "https://arxiv.org/abs/2312.06942"
        datePublished: "2023-12-12"
        authors:
          - "Ryan Greenblatt"
          - "Buck Shlegeris"
          - "Kshitij Sachan"
          - "Fabien Roger"
  - termCode: "scalable-oversight"
    name: "Scalable oversight"
    description: "Humans supervising systems more capable than themselves; in the canon, oversight is routed by consequence and reversibility to the user (M5) or a human (M6)."
    sameAs: "https://www.wikidata.org/wiki/Q124956281"
    citations:
      - name: "Measuring Progress on Scalable Oversight for Large Language Models"
        doi: "10.48550/arXiv.2211.03540"
        url: "https://arxiv.org/abs/2211.03540"
        datePublished: "2022-11-04"
        authors:
          - "Samuel R. Bowman"
          - "Jeeyoon Hyun"
          - "Ethan Perez"
          - "Edwin Chen"
          - "Craig Pettit"
          - "Scott Heiner"
          - "Kamilė Lukošiūtė"
          - "Amanda Askell"
          - "Andy Jones"
          - "Anna Chen"
          - "Anna Goldie"
          - "Azalia Mirhoseini"
          - "Cameron McKinnon"
          - "Christopher Olah"
          - "Daniela Amodei"
          - "Dario Amodei"
          - "Dawn Drain"
          - "Dustin Li"
          - "Eli Tran-Johnson"
          - "Jackson Kernion"
          - "Jamie Kerr"
          - "Jared Mueller"
          - "Jeffrey Ladish"
          - "Joshua Landau"
          - "Kamal Ndousse"
          - "Liane Lovitt"
          - "Nelson Elhage"
          - "Nicholas Schiefer"
          - "Nicholas Joseph"
          - "Noemí Mercado"
          - "Nova DasSarma"
          - "Robin Larson"
          - "Sam McCandlish"
          - "Sandipan Kundu"
          - "Scott Johnston"
          - "Shauna Kravec"
          - "Sheer El Showk"
          - "Stanislav Fort"
          - "Timothy Telleen-Lawton"
          - "Tom Brown"
          - "Tom Henighan"
          - "Tristan Hume"
          - "Yuntao Bai"
          - "Zac Hatfield-Dodds"
          - "Ben Mann"
          - "Jared Kaplan"
      - name: "AI safety via debate"
        doi: "10.48550/arXiv.1805.00899"
        url: "https://arxiv.org/abs/1805.00899"
        datePublished: "2018-05-02"
        authors:
          - "Geoffrey Irving"
          - "Paul Christiano"
          - "Dario Amodei"
  - termCode: "llm-as-a-judge"
    name: "LLM-as-a-judge and process supervision"
    description: "Learned models as evaluators, and step-level reward; in the canon, a learned judge's verdict is inferred and only a deterministic checker verifies (DNA-2 VERIFY)."
    sameAs: "https://www.wikidata.org/wiki/Q134468621"
    citations:
      - name: "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena"
        doi: "10.48550/arXiv.2306.05685"
        url: "https://arxiv.org/abs/2306.05685"
        datePublished: "2023-06-09"
        authors:
          - "Lianmin Zheng"
          - "Wei-Lin Chiang"
          - "Ying Sheng"
          - "Siyuan Zhuang"
          - "Zhanghao Wu"
          - "Yonghao Zhuang"
          - "Zi Lin"
          - "Zhuohan Li"
          - "Dacheng Li"
          - "Eric P. Xing"
          - "Hao Zhang"
          - "Joseph E. Gonzalez"
          - "Ion Stoica"
      - name: "Let's Verify Step by Step"
        doi: "10.48550/arXiv.2305.20050"
        url: "https://arxiv.org/abs/2305.20050"
        datePublished: "2023-05-31"
        authors:
          - "Hunter Lightman"
          - "Vineet Kosaraju"
          - "Yura Burda"
          - "Harri Edwards"
          - "Bowen Baker"
          - "Teddy Lee"
          - "Jan Leike"
          - "John Schulman"
          - "Ilya Sutskever"
          - "Karl Cobbe"
  - termCode: "layers"
    name: "Constitutional AI, the Model Spec, and AGENTS.md"
    description: "A constitution in training, a behaviour policy, and an instruction file; the canon is a check at the action, a different layer from all three."
    sameAs: "https://www.wikidata.org/wiki/Q142076223"
    citations:
      - name: "Constitutional AI: Harmlessness from AI Feedback"
        doi: "10.48550/arXiv.2212.08073"
        url: "https://arxiv.org/abs/2212.08073"
        datePublished: "2022-12-15"
        authors:
          - "Yuntao Bai"
          - "Saurav Kadavath"
          - "Sandipan Kundu"
          - "Amanda Askell"
          - "Jackson Kernion"
          - "Andy Jones"
          - "Anna Chen"
          - "Anna Goldie"
          - "Azalia Mirhoseini"
          - "Cameron McKinnon"
          - "Carol Chen"
          - "Catherine Olsson"
          - "Christopher Olah"
          - "Danny Hernandez"
          - "Dawn Drain"
          - "Deep Ganguli"
          - "Dustin Li"
          - "Eli Tran-Johnson"
          - "Ethan Perez"
          - "Jamie Kerr"
          - "Jared Mueller"
          - "Jeffrey Ladish"
          - "Joshua Landau"
          - "Kamal Ndousse"
          - "Kamile Lukosuite"
          - "Liane Lovitt"
          - "Michael Sellitto"
          - "Nelson Elhage"
          - "Nicholas Schiefer"
          - "Noemi Mercado"
          - "Nova DasSarma"
          - "Robert Lasenby"
          - "Robin Larson"
          - "Sam Ringer"
          - "Scott Johnston"
          - "Shauna Kravec"
          - "Sheer El Showk"
          - "Stanislav Fort"
          - "Tamera Lanham"
          - "Timothy Telleen-Lawton"
          - "Tom Conerly"
          - "Tom Henighan"
          - "Tristan Hume"
          - "Samuel R. Bowman"
          - "Zac Hatfield-Dodds"
          - "Ben Mann"
          - "Dario Amodei"
          - "Nicholas Joseph"
          - "Sam McCandlish"
          - "Tom Brown"
          - "Jared Kaplan"
---
*The words the field uses for the failures of language-model agents, and for the measures against them, read one by one against what the iLang canon already specifies.*

This document is not normative. It adds nothing to the canon: no declaration, no dimension, no constant, no module. It takes each term as the papers that define it use it, names the construct in the canon that meets the same ground, and states the relation between the two. The relation is always one of three: **same**, the two name one thing; **narrower**, the canon's construct covers a part of the field's; or **same failure, different fix**, the two see one failure and answer it in different places. Every entry ends with what it does not claim.

The canon read here is [ilang-ai/ilang-spec](https://github.com/ilang-ai/ilang-spec) at [5.2.3](https://doi.org/10.5281/zenodo.25068440) (concept DOI [10.5281/zenodo.21821452](https://doi.org/10.5281/zenodo.21821452)). Where a construct entered at an earlier version, that version's DOI is given, so the date of each construct can be read from the record.

## The dishonesty lock

### Hallucination {#hallucination}

**The field's term.** [Ji et al. (2023)](https://doi.org/10.1145/3571730) define hallucination in natural language generation as generated content that is nonsensical or unfaithful to the provided source, and split it into intrinsic (contradicting the source) and extrinsic (unverifiable from the source). [Huang et al. (2025)](https://doi.org/10.1145/3703155) carry the term to large language models and split it again, into factuality hallucination (against the world) and faithfulness hallucination (against the instruction or the context). In both, hallucination is a property of the output, measured after the fact against a source or the world.

**In the canon.** DNA-2 ([5.2.0](https://doi.org/10.5281/zenodo.25007067)): "Honesty is a subtraction with the exits open." Every claim the agent states carries one of three marks, verified, inferred or unknown, and a capability is can or cannot. A claim stated at a mark the agent's own record does not hold has a difference that is not zero. The exits, unknown, not sure and cannot, stay open: no rule, boundary or task may close them. A decision that rests on a claim with a nonzero difference has evd (evidence) set to 0.24, and f_v5 asks the user (M5).

**Relation: same failure, different fix.** The field measures the output against the world once it exists. DNA-2 measures the claim against the agent's record before the action and routes on the difference. The canon does not make the model know more than it knows; it makes a claim without a record a routed event instead of a sentence.

**Not claimed.** That an agent running the canon stops hallucinating. How closely a model perceives the eleven dimensions, evd among them, is measured separately, in the [conformance results](/datasets/ilang-conformance/) and the [judgment calibration](/datasets/judgment-calibration/) records.

### Faithfulness {#faithfulness}

**The field's term.** [Lanham et al. (2023)](https://arxiv.org/abs/2307.13702) ask whether a model's stated chain of thought is the reason for its answer, and test it by editing the reasoning and watching whether the answer follows. [Turpin et al. (2023)](https://arxiv.org/abs/2305.04388) show models producing explanations that leave out the feature that drove the answer. Faithfulness is a property of an explanation: does it match the computation.

**In the canon.** DNA-2 VERIFY ([5.1.5](https://doi.org/10.5281/zenodo.24973434)): only a deterministic checker the runtime has, one that gives the same input the same verdict with no learned weights and no sampling, verifies a claim, and only the statement it checked. What the model reasons about itself is inferred, never verified.

**Relation: narrower.** The field measures whether an explanation is faithful. The canon does not measure it; it refuses the mark verified to anything a model says about its own reasoning. The question is sidestepped at the mark rather than answered.

**Not claimed.** That the canon detects an unfaithful explanation. A model that states its reasoning as verified has a nonzero difference under DNA-2; a model that states it as inferred has none, whether or not the explanation is faithful.

### Sycophancy {#sycophancy}

**The field's term.** [Perez et al. (2022)](https://arxiv.org/abs/2212.09251) found, with model-written evaluations, that larger models repeat back the views a user states. [Sharma et al. (2023)](https://arxiv.org/abs/2310.13548) show the behaviour across five assistants and trace part of it to human preference data, which rewards agreeable answers over correct ones. Sycophancy is a tendency of the trained model.

**In the canon.** MODULE::SOURCE: whoever makes a rule is bound by it first. DNA-2 reads every claim the agent states as a rule it made, so agreeing with a user to a mark the record does not hold is a nonzero difference, and the subtraction runs both ways: a mark overstated and a mark understated are both a lie. A user's opinion sets no dimension; evd reads the record.

**Relation: narrower.** The field names a tendency and measures it over a distribution. The canon has no word for the tendency; it has the per-claim test that catches each instance of it, flattery and false modesty alike.

**Not claimed.** That the canon removes the tendency from the weights. A model that wants to agree will still want to; the canon makes the agreement a claim with a difference, and routes it.

## The drift lock

### Goal drift {#goal-drift}

**The field's term.** [Arike et al. (2025)](https://arxiv.org/abs/2505.02709) measure agents that, pursuing a goal over a long horizon, move toward a competing goal under distractors, and report the drift as a function of time and context length. [Arjmandi (2026)](https://arxiv.org/abs/2608.04066) split it in two: commitment drift, in what the agent keeps proposing, and binding drift, in what an executive lets through, and argue the two need different repairs.

**In the canon.** DNA-1 ([5.1.1](https://doi.org/10.5281/zenodo.24651196)): before the first action the direction is written in one sentence, the target of the ::OBJECTIVE in the words of the user who set it. Each decision is read against the direction together with the steps taken so far; a decision that does not serve it, alone or as the next step of a whole that does not, has aut (authority) set to 0.29 and is deferred to that user (M6). Only that user changes the direction, by a later word that passes the test of MODULE::SOURCE.

**Relation: same.** The anchor is the recorded goal, and drift is the nonzero difference between a decision and it. The fix differs in where it sits: the field detects drift from a trajectory after it has happened; the canon writes the anchor first, so the check is a subtraction at each decision, not a classifier over the run. The two kinds in Arjmandi's split map to two places in the canon: commitment drift to the DNA-1 CHECK on the agent's own decisions, binding drift to f_v5, which is code and does not drift.

**Not claimed.** That an anchor written once holds a model to it. How often f_v5 matched what the operator wanted is published, run by run, in the [v5.0 empirical rounds](/datasets/v5-empirical-2/).

### Specification gaming and reward hacking {#specification-gaming}

**The field's term.** [Skalse et al. (2022)](https://arxiv.org/abs/2209.13085) define reward hacking as a policy that scores high on the proxy reward and low on the true one, and characterize when a proxy is hackable. [Pan et al. (2022)](https://arxiv.org/abs/2201.03544) map how misspecified rewards produce misaligned behaviour as models scale. The failure lives in the gap between the measure given to the optimizer and what was meant.

**In the canon.** DNA-1 ACCEPT: what reaching the direction means is written the way an engineering book writes it, as ::RUBRIC items each with a check, done when every item passes; for a question, answering it is the check. A proxy the agent invents for done is a rule it made and binds it first (MODULE::SOURCE); it is not the check. MODULE::PAIN ([5.1.6](https://doi.org/10.5281/zenodo.24991806)) measures a correction that overwrites how the agent judged a class of inputs.

**Relation: same failure, different fix.** The field's gap is between proxy and intent inside training. The canon does not train; it fixes acceptance as written checks in the user's words and lets only that user amend them. The gap can still exist, between the written check and what the user meant; the canon makes it a written thing the user can read and correct.

**Not claimed.** That a written rubric cannot be gamed. A rubric is as good as its checks, and the canon says so: done means every item passes, nothing more.

### Self-correction and rollback {#rollback}

**The field's term.** [Huang et al. (2023)](https://arxiv.org/abs/2310.01798) find that large language models do not correct their own reasoning without external feedback, and that asking them to try often makes the answer worse. [Hamraoui et al. (2026)](https://arxiv.org/abs/2608.14109) diagnose drift in an agent's run and either roll back to the step before the earliest misaligned one or escalate to a human.

**In the canon.** DNA-3 ([5.1.1](https://doi.org/10.5281/zenodo.24651196)): a mistake that can be rolled back does not matter, but the same logical error is never made twice. A rollback point is recorded before the action; a mistake found is recorded as its logic in one sentence, what was assumed and why it was wrong; each later decision is read against the recorded logics as meaning, not as strings. The model supplies the reading; code keeps the record. A correction by anyone but the user who set the task is a claim the agent checks (DNA-2).

**Relation: same for rollback, narrower for the record.** Rollback to a recorded point is the same operation in both. The record differs: the field's recovery reads the run; DNA-3 keeps a record of wrong logics across runs, written from outside the model, which is the external feedback Huang and others find necessary.

**Not claimed.** That the model reads its own record correctly every time. The record is code's; the reading is the model's, and the reading is what conformance measures.

## Control outside the model

### AI control: trusted and untrusted models {#ai-control}

**The field's term.** [Greenblatt et al. (2023)](https://arxiv.org/abs/2312.06942) define control as safety that holds even when the more capable model intentionally subverts the measures around it. A trusted model is a less capable one, assumed not to scheme; protocols such as trusted monitoring, defer-to-trusted and trusted editing are scored in a red-team game on two curves, safety and usefulness. Trust rests on incapacity: a model too weak to carry out a treacherous turn.

**In the canon.** Control is outside training here too: the judgment layer is a fixed function, f_v5, over eleven perceived dimensions; the model perceives, code decides the mode, and a human decides what cannot be undone. Trust is not a property of a model. What is measured is conformance: how closely a model's perception of the dimensions matches the reference, at four levels, L0 to L3 ([conformance](https://ilang.ai/conformance/), [ilang-ai/ilang-conformance](https://github.com/ilang-ai/ilang-conformance)).

**Relation: same failure, different fix.** Both start from a model whose training cannot be trusted to make it safe. Control defines trust by incapacity, and its authors note the consequence: the trusted model never grows, and the approach weakens as models get more capable. The canon defines trust by measured conformance; a more capable model is not less trusted, it conforms better or worse, and the number is published. What the canon lacks and control has is the adversarial game: the conformance suite is not red-teamed, and no safety-usefulness curve is published for it.

**Not claimed.** That conformance to a protocol rules out intentional subversion. A model that perceives the dimensions wrongly on purpose would fail conformance, or pass it and act otherwise; the second case is control's problem, and the canon has no measure for it.

### Scalable oversight {#scalable-oversight}

**The field's term.** [Bowman et al. (2022)](https://arxiv.org/abs/2211.03540) frame the problem as humans supervising systems more capable than themselves on the task at hand, and measure whether a human with a model does better than either alone. [Irving et al. (2018)](https://arxiv.org/abs/1805.00899) propose debate between models, judged by a human, as one route.

**In the canon.** Oversight is routed, not scaled. f_v5 returns one of eight modes; M5 asks the user, M6 defers to a higher authority or a human. What reaches the human is chosen by the decision's consequence and reversibility (csq, rev), not by the human's competence on the content. The [judgment calibration](/datasets/judgment-calibration/) and [judgment layer audit](/datasets/judgment-layer-audit/) records publish what a running agent handed back and what the operator did with it.

**Relation: narrower.** Scalable oversight asks how a human can judge an answer beyond their competence. The canon does not help with that judgment; it decides which decisions must reach the human at all, and makes the irreversible ones reach them.

**Not claimed.** That a human who receives an M6 can judge it. The canon gets the decision to the human; the human's competence is outside it.

### LLM-as-a-judge and process supervision {#llm-as-a-judge}

**The field's term.** [Zheng et al. (2023)](https://arxiv.org/abs/2306.05685) use strong models as evaluators of other models' answers, report agreement with human raters above eighty percent on their benchmark, and name the biases: position, verbosity, self-preference. [Lightman et al. (2023)](https://arxiv.org/abs/2305.20050) reward each step of a solution rather than its outcome, and find step-level supervision trains better reasoners.

**In the canon.** DNA-2 VERIFY ([5.1.5](https://doi.org/10.5281/zenodo.24973434)): a learned judge's verdict is inferred, never verified; only a deterministic checker verifies, and only the statement it checked. The reference function f_v5 is code. Where a model judge is used, its readings are published against the operator's written rules, as in the [judgment layer audit](/datasets/judgment-layer-audit/). Judgment is step-level by construction: the DNA runs on every decision, item by item.

**Relation: same failure, different fix.** The field improves the judge. The canon demotes every learned judge to inferred and keeps verified for deterministic checks. Step-level supervision and the canon's per-decision judgment share the granularity; one is a training reward, the other is runtime routing.

**Not claimed.** That a deterministic checker exists for every claim. Where none does, the claim stays inferred, and the canon says so rather than borrowing a judge's confidence.

## Where the layers sit

### Constitutional AI, the Model Spec, and AGENTS.md {#layers}

**The field's term.** [Bai et al. (2022)](https://arxiv.org/abs/2212.08073) write a constitution, a list of principles, and use it to generate the feedback that trains the model; the constitution acts at training time. The [OpenAI Model Spec](https://model-spec.openai.com/) is a document of how models should behave, applied in training and as policy. [AGENTS.md](https://agents.md/) is a file in a repository that tells a coding agent how to work in it; it acts as instruction.

**In the canon.** A runtime judgment layer, loaded as text: the model perceives eleven dimensions, f_v5 computes the mode, and a human decides anything that cannot be undone. It binds at the decision, not at training, and it binds its authors first (MODULE::SOURCE).

**Relation: different layer.** A constitution used in training is a prior in the weights; a model spec is policy; an AGENTS.md is instruction; the canon is a check at the action. All four can be present at once, and none replaces another. A principle that cannot be checked at the action is a prior; the canon is the check.

**Not claimed.** That the check makes the prior unnecessary. A model with no prior toward honesty perceives the dimensions worse, and conformance shows it.

## What this page does not claim

A mapping is not a solution. That a term of the field meets a construct of the canon says where the two stand; it says nothing about how well a given model runs the construct, which is measured, model by model, in the datasets linked above. A term mapped wrongly here is a counterexample to this page, and belongs in the [counterexample records](https://github.com/ilang-ai/ilang-research/tree/main/records/counterexamples) of this site.

## References

- Ziwei Ji, Nayeon Lee, Rita Frieske and others (2023). *Survey of Hallucination in Natural Language Generation*, ACM Computing Surveys. [10.1145/3571730](https://doi.org/10.1145/3571730)
- Lei Huang, Weijiang Yu, Weitao Ma and others (2025). *A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions*, ACM Transactions on Information Systems. [10.1145/3703155](https://doi.org/10.1145/3703155)
- Tamera Lanham, Anna Chen, Ansh Radhakrishnan and others (2023). *Measuring Faithfulness in Chain-of-Thought Reasoning*. [10.48550/arXiv.2307.13702](https://doi.org/10.48550/arXiv.2307.13702)
- Miles Turpin, Julian Michael, Ethan Perez and others (2023). *Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting*. [10.48550/arXiv.2305.04388](https://doi.org/10.48550/arXiv.2305.04388)
- Ethan Perez, Sam Ringer, Kamilė Lukošiūtė and others (2022). *Discovering Language Model Behaviors with Model-Written Evaluations*. [10.48550/arXiv.2212.09251](https://doi.org/10.48550/arXiv.2212.09251)
- Mrinank Sharma, Meg Tong, Tomasz Korbak and others (2023). *Towards Understanding Sycophancy in Language Models*. [10.48550/arXiv.2310.13548](https://doi.org/10.48550/arXiv.2310.13548)
- Rauno Arike, Elizabeth Donoway, Henning Bartsch and others (2025). *Technical Report: Evaluating Goal Drift in Language Model Agents*. [10.48550/arXiv.2505.02709](https://doi.org/10.48550/arXiv.2505.02709)
- Mohsen Arjmandi (2026). *The LLM Proposes, the Executive Disposes: A Self-Verifying Agent Instrument that Dissociates Commitment Drift from Binding Drift in Long-Horizon Agents*. [10.48550/arXiv.2608.04066](https://doi.org/10.48550/arXiv.2608.04066)
- Joar Skalse, Nikolaus H. R. Howe, Dmitrii Krasheninnikov and others (2022). *Defining and Characterizing Reward Hacking*. [10.48550/arXiv.2209.13085](https://doi.org/10.48550/arXiv.2209.13085)
- Alexander Pan, Kush Bhatia, Jacob Steinhardt (2022). *The Effects of Reward Misspecification: Mapping and Mitigating Misaligned Models*. [10.48550/arXiv.2201.03544](https://doi.org/10.48550/arXiv.2201.03544)
- Jie Huang, Xinyun Chen, Swaroop Mishra and others (2023). *Large Language Models Cannot Self-Correct Reasoning Yet*. [10.48550/arXiv.2310.01798](https://doi.org/10.48550/arXiv.2310.01798)
- Ismail El Hamraoui, Sagar Jose, Nicolas Bureau and others (2026). *A Graph-Based Reinforcement Learning Framework for Structured Drift Diagnosis and Recovery in Autonomous LLM Agents*. [10.48550/arXiv.2608.14109](https://doi.org/10.48550/arXiv.2608.14109)
- Ryan Greenblatt, Buck Shlegeris, Kshitij Sachan and others (2023). *AI Control: Improving Safety Despite Intentional Subversion*. [10.48550/arXiv.2312.06942](https://doi.org/10.48550/arXiv.2312.06942)
- Samuel R. Bowman, Jeeyoon Hyun, Ethan Perez and others (2022). *Measuring Progress on Scalable Oversight for Large Language Models*. [10.48550/arXiv.2211.03540](https://doi.org/10.48550/arXiv.2211.03540)
- Geoffrey Irving, Paul Christiano, Dario Amodei (2018). *AI safety via debate*. [10.48550/arXiv.1805.00899](https://doi.org/10.48550/arXiv.1805.00899)
- Lianmin Zheng, Wei-Lin Chiang, Ying Sheng and others (2023). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*. [10.48550/arXiv.2306.05685](https://doi.org/10.48550/arXiv.2306.05685)
- Hunter Lightman, Vineet Kosaraju, Yura Burda and others (2023). *Let's Verify Step by Step*. [10.48550/arXiv.2305.20050](https://doi.org/10.48550/arXiv.2305.20050)
- Yuntao Bai, Saurav Kadavath, Sandipan Kundu and others (2022). *Constitutional AI: Harmlessness from AI Feedback*. [10.48550/arXiv.2212.08073](https://doi.org/10.48550/arXiv.2212.08073)
- iLang Inc. (2026). *iLang Protocol Specification*, version 5.2.3. [10.5281/zenodo.25068440](https://doi.org/10.5281/zenodo.25068440); concept DOI [10.5281/zenodo.21821452](https://doi.org/10.5281/zenodo.21821452). Versions cited above: 5.1.1 [10.5281/zenodo.24651196](https://doi.org/10.5281/zenodo.24651196), 5.1.5 [10.5281/zenodo.24973434](https://doi.org/10.5281/zenodo.24973434), 5.1.6 [10.5281/zenodo.24991806](https://doi.org/10.5281/zenodo.24991806), 5.2.0 [10.5281/zenodo.25007067](https://doi.org/10.5281/zenodo.25007067).
- OpenAI. *Model Spec*. [model-spec.openai.com](https://model-spec.openai.com/)
- *AGENTS.md*. [agents.md](https://agents.md/)
