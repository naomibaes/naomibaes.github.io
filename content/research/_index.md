---
title: Research
type: landing
design:
  spacing: "2rem"
sections:
  - block: markdown
    content:
      title: ""
      text: |
        <h1>Research</h1>

        My research asks **how socially important concepts are expressed and change in language, and how we can study these patterns reliably**.

        I bring together **psychology, linguistics and natural language processing** around three connected questions. Mental health language is a central empirical focus, alongside collaborative studies of stigma, dehumanization and shared social concepts.
    design:
      columns: 1
      css_class: research-overview-wide
  - block: markdown
    content:
      title: ""
      text: |
        <h2 class="research-stream-heading" data-research-stream="methods">Computational Methods &amp; Evaluation</h2>

        **Do our computational methods measure what we intend them to measure?**

        {{< research-figure id="methods" >}}

        **Method development and construct validation should occur in tandem.** Computational results are often used to test theories or draw inferences about the world, so we need evidence that the measures capture as much of the intended constructs as possible.

        I led the development of **SIBling**, which distinguishes three major dimensions of lexical semantic change (Sentiment, Intensity and Breadth), and **LSC-Eval**, which offers a framework to evaluate methods using controlled synthetic changes. I also co-developed **SenseRel** (Types and Dimensions of Word Sense Relations) and the **Mental Health Stigma Types Benchmark**, which support model evaluation against human judgments and annotations.

        TL;DR: Constructs (especially linguistic and social science ones) are often fuzzy, and our measures are imperfect estimates. I use theory, human judgments and controlled comparisons to attempt to minimize measurement error. **Interpretability matters:** the goal is to clarify what a result captures and which inferences it can support while improving measurement and model development.

        [Methods and tools in detail](/research/methods-tools/) · [Papers in this stream](/publication/#methods)
    design:
      columns: 1
      css_class: research-overview-wide research-stream-illustrated
  - block: markdown
    content:
      title: ""
      text: |
        <h2 class="research-stream-heading" data-research-stream="language-culture">Language Change &amp; Cultural Change</h2>

        **How do mental health concepts change in meaning, and what can we infer about cultural change?**

        {{< research-figure id="language" >}}

        I study how the meanings (connotations and uses) of mental health-related terms change across contexts and over time, including *trauma*, *mental illness*, *ADHD* and *schizophrenia*. Theories from historical semantics and psychology's 'concept creep' inform which forms of change I examine and how I interpret them.

        **Theory guides both measurement and interpretation.** For example, horizontal concept creep involves sense extension to new kinds of phenomena or contexts. I examine whether the lexeme is used in a wider range of linguistic contexts while the dominant sense remains stable.

        I then use these trends to draw theory-guided inferences about cultural change, examining the evidence for claims about normalization, pathologization and concept creep.

        [Language and cultural change in detail](/research/mental-health-language/) · [Papers in this stream](/publication/#language-culture)
    design:
      columns: 1
      css_class: research-overview-wide research-stream-illustrated
  - block: markdown
    content:
      title: ""
      text: |
        <h2 class="research-stream-heading" data-research-stream="cognition-communication">Cognition &amp; Communication</h2>

        **How are social judgments, stereotypes and shared understandings expressed in language?**

        {{< research-figure id="cognition" >}}

        My collaborative work examines **mental health stigma**, **gendered dehumanization in online communities**, and **lay definitions of the common good**. These studies connect substantive psychological questions with natural language processing.

        The [stigma benchmark](/publication/journal-article_2026_aacl-main/) provides a theory-grounded, human-annotated resource for evaluating stigma detection and classification in online communication. Our findings support treating stigma as a distinct construct from negative sentiment and toxicity. The [dehumanization study](/publication/journal-article_2026_icwsm/) examines multiple dimensions of dehumanizing language associated with women and men in incel forums.

        [Cognition and communication in detail](/research/social-meaning/) · [Papers in this stream](/publication/#cognition-communication)
    design:
      columns: 1
      css_class: research-overview-wide research-stream-illustrated
  - block: markdown
    id: data-approach
    content:
      title: ""
      text: |
        <h2>Studying society and culture through language</h2>

        I use naturally occurring human language as a window into cultural and societal change. I focus primarily on written text (e.g., scientific abstracts, historical books, news media, online discussions and survey responses). I (attempt to) build reproducible workflows that combine statistical analysis with natural language processing, including language models, to study text collections containing hundreds of millions of words and millions of posts.

        Examples of scale in these studies: [~501 million words in the general-English SIBling analysis](https://aclanthology.org/2024.acl-long.76/); [10.3 million forum posts](https://ojs.aaai.org/index.php/ICWSM/article/download/42632/50192).
    design:
      columns: 1
      css_class: research-overview-wide research-data-callout
  - block: markdown
    content:
      title: ""
      text: |
        <h2>Developing directions</h2>

        <h3>Diachronic framing</h3>

        **How do ways of framing public issues and social groups change over time?**

        {{< research-figure id="framing" >}}

        My developing focus is **diachronic framing**: how ways of representing public issues and social groups change over time, and how those changes relate to cultural and psychological processes. This extends my work on word meanings towards changing frames and social representations.

    design:
      columns: 1
      css_class: research-overview-wide research-stream-illustrated
      spacing:
        padding: ["2rem", "0", "0.5rem", "0"]
  - block: markdown
    content:
      title: ""
      text: |
        <h3>MindShift</h3>

        **How do people and language models interpret psychiatric terms across clinical and everyday contexts?**

        {{< research-figure id="mindshift" >}}

        As a co-investigator on **[MindShift](https://mindshiftresearch.github.io/)** (2027–2029), I will contribute to research on how psychiatric terms are used and interpreted across clinical and everyday contexts, including whether language models can recover their intended meanings and emotional significance, and the implications for human-AI interaction.
    design:
      columns: 1
      css_class: research-overview-wide research-stream-illustrated
      spacing:
        padding: ["0.5rem", "0", "2rem", "0"]
  - block: markdown
    content:
      title: ""
      text: |
        <h2>Resources and research community</h2>

        [Projects and pipelines](/project/) · [Code, data and benchmarks](/resources/) · [Talks and presentations](/talks/)

        I also contribute to **[science-of-science research](/publication/#science-of-science)** on scientific recognition, disciplinary organisation within institutions and the structure of psychology. With Nick Haslam, I examined [bibliometric predictors and disciplinary differences in election to the Australian Academy of Science](/publication/scientific-eminence-2023/).

        My community roles include Program Chair of LChange’26 and Australian English co-lead for SemEval 2026 Task 7; see [academic service and funding](/awards/) for details.

    design:
      columns: 1
      css_class: research-overview-wide
---
