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

        **How can we tell whether computational methods measure what we intend them to measure?**

        {{< research-figure id="methods" >}}

        I develop and evaluate methods for measuring specific aspects of meaning. Psychological and linguistic theory guide the choice of constructs; human judgments, annotated data and controlled comparisons help test what the measures capture.

        I led the development of **SIBling**, which distinguishes Sentiment, Intensity and Breadth, and **LSC-Eval**, which tests methods using controlled synthetic changes. I also co-developed **SenseRel** and the **mental health stigma benchmark**, which support evaluation against human judgments and annotations.

        The [schizophrenia sense-tracking study](/publication/workshop-paper-2026_sense-prevalence/) illustrates why measurement matters: distributional change scores increased even while estimated sense proportions remained stable.

        [Methods and tools in detail](/research/methods-tools/) · [Papers in this stream](/publication/#methods)
    design:
      columns: 1
      css_class: research-overview-wide research-stream-illustrated
  - block: markdown
    content:
      title: ""
      text: |
        <h2 class="research-stream-heading" data-research-stream="language-culture">Language Change &amp; Cultural Change</h2>

        **How do mental health concepts change across contexts and over time?**

        {{< research-figure id="language" >}}

        I study changes in the meanings, connotations and uses of mental health terms, including *trauma*, *mental illness*, *ADHD* and *schizophrenia*. Drawing on historical semantics and psychological research on concept creep, I distinguish changes in frequency, contextual breadth, sentiment and intensity.

        A key question is whether different sources and measures support the same account of change. The [identity-first/person-first language study](/publication/journal-article_2026_if_pf/) also examines changes in referring expressions across books and news media, with different trajectories across conditions.

        The aim is to establish what changes in language, in which sources and along which dimensions, and to examine the cultural and psychological significance of those patterns. This provides evidence for debates about normalization, pathologization and concept creep.

        [Language and cultural change in detail](/research/mental-health-language/) · [Papers in this stream](/publication/#language-culture)
    design:
      columns: 1
      css_class: research-overview-wide research-stream-illustrated
  - block: markdown
    content:
      title: ""
      text: |
        <h2 class="research-stream-heading" data-research-stream="cognition-communication">Cognition &amp; Communication</h2>

        **How are social judgments and shared understandings expressed in language?**

        {{< research-figure id="cognition" >}}

        My collaborative work examines **mental health stigma**, **gendered dehumanization in online communities**, and **lay definitions of the common good**. These studies connect substantive psychological questions with corpus analysis, human annotation and model evaluation.

        The [stigma benchmark](/publication/journal-article_2026_aacl-main/) shows why sentiment and toxicity classifiers cannot be assumed to measure stigma, and provides a resource for evaluating language models against human annotations. The [dehumanization study](/publication/journal-article_2026_icwsm/) examines multiple dimensions of dehumanizing language associated with women and men in incel forums.

        [Cognition and communication in detail](/research/social-meaning/) · [Papers in this stream](/publication/#cognition-communication)
    design:
      columns: 1
      css_class: research-overview-wide research-stream-illustrated
  - block: markdown
    id: data-approach
    content:
      title: ""
      text: |
        <h2>Data and analytical approach</h2>

        I focus on naturally occurring human language, primarily written text. I build reproducible pipelines to analyse scientific abstracts, historical books, news media, online discussions and survey responses, combining linguistic preprocessing, statistical modelling and transformer-based NLP across corpora containing hundreds of millions of words and millions of posts.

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

        **How do ways of framing social groups and public issues change over time?**

        {{< research-figure id="framing" >}}

        My developing focus is **diachronic framing**: how ways of representing social groups and public issues change over time, and how those changes relate to cultural and psychological processes. This extends my work on word meanings towards changing frames and social representations.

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

        I also contribute to **[science-of-science research](/publication/#science-of-science)** on scientific recognition, disciplinary organisation within institutions and the structure of psychology. With Nick Haslam, I examined [bibliometric predictors and disciplinary differences in election to the Australian Academy of Science](/publication/scientific-eminence-2023/). Differences between fields remained after accounting for a composite citation index; [independent reporting](https://connectsci.au/news/news-parent/5791/In-the-Academy-of-Science-are-some-sciences-more) included a response from the Academy.

        My community roles include Program Chair of LChange’26 and Australian English co-lead for SemEval 2026 Task 7; see [academic service and funding](/awards/) for details.

    design:
      columns: 1
      css_class: research-overview-wide
---
