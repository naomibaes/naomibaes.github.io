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

        My research brings together **psychology, linguistics and natural language processing** to investigate meaning, social representations and cultural change.

        I draw on psychological and linguistic theory to develop and evaluate computational methods, and use these methods to address questions across psychology and other social sciences at scale.
    design:
      columns: 1
      css_class: research-overview-wide
  - block: markdown
    content:
      title: ""
      text: |
        <h2 class="research-stream-heading" data-research-stream="methods">Computational Methods &amp; Evaluation</h2>

        {{< research-figure id="methods" >}}

        **How can we test whether computational measures and models capture the phenomena they are intended to represent?**

        I led the development of **SIBling**, which separates semantic change into Sentiment, Intensity and Breadth, and **LSC-Eval**, which uses controlled synthetic data to test methods’ sensitivity to different kinds of change. I also co-developed **SenseRel**, a benchmark of relations between word senses, and a theory-grounded benchmark for evaluating mental health stigma in online communication.

        Psychological theory and human judgments inform how I design and evaluate computational measures. For example, SIBling combines distributional semantics with human valence and arousal ratings to distinguish affective dimensions of change. It also uses contextualized embeddings to measure semantic breadth, linking linguistic accounts of generalization and specialization with psychological research on concept creep. This connects linguistic theories of meaning with construct validity: checking whether measures capture the phenomena they are intended to represent.

        [Methods and tools in detail](/research/methods-tools/) · [Papers in this stream](/publication/#methods)
    design:
      columns: 1
      css_class: research-overview-wide research-stream-illustrated
  - block: markdown
    content:
      title: ""
      text: |
        <h2 class="research-stream-heading" data-research-stream="language-culture">Language Change &amp; Cultural Change</h2>

        {{< research-figure id="language" >}}

        **What do changing word meanings and representations reveal about cultural and psychological change?**

        My established work draws on **historical semantics and psychological research on concept creep** to examine changes in mental health language, including *trauma*, *anxiety*, *depression*, *mental illness*, *ADHD* and *schizophrenia*. It distinguishes changes in breadth, sentiment and intensity, and links their semantic shifts to cultural shifts (e.g., stigmatization, normalization, pathologization, concept creep).

        [Language and cultural change in detail](/research/mental-health-language/) · [Papers in this stream](/publication/#language-culture)
    design:
      columns: 1
      css_class: research-overview-wide research-stream-illustrated
  - block: markdown
    content:
      title: ""
      text: |
        <h2 class="research-stream-heading" data-research-stream="cognition-communication">Cognition &amp; Communication</h2>

        {{< research-figure id="cognition" >}}

        **How are people and groups described and evaluated, and what shared understandings appear in language?**

        My collaborative work examines dehumanization in online communities, mental health stigma, identity-first and person-first language, and lay understandings of the common good. These studies connect natural language processing with specific psychological questions about social evaluation, identity and shared meaning.

        This work also informs evaluation: for example, the stigma benchmark tests whether language models capture forms of stigma that conventional sentiment and toxicity classifiers miss.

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

        {{< research-figure id="framing" >}}

        My developing focus is **diachronic framing**: how ways of representing social groups and public issues change over time, and what those changes reveal about cultural and psychological processes. This extends my work on word meanings towards changing frames and social representations.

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

        {{< research-figure id="mindshift" >}}

        As a co-investigator on **[MindShift](https://mindshiftresearch.github.io/)** (2027–2029), I am also contributing to research on how psychiatric terms are used and interpreted across clinical and everyday contexts, and whether language models can recover their intended meanings and emotional significance - and what impact this ultimately has on human-AI interaction.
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

        I have also enjoyed contributing to **[science-of-science research](/publication/#science-of-science)** on predictors of scientific recognition, disciplinary organisation within institutions and the structure of psychology as a scientific discipline. My community roles include Program Chair of LChange’26 and Australian English co-lead for SemEval 2026 Task 7; see [academic service and funding](/awards/) for details.

    design:
      columns: 1
      css_class: research-overview-wide
---
