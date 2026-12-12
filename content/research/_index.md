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

        **Method development and construct validation go hand in hand.** When computational results are used to test theories or draw inferences about the world, we need evidence that the measures track the intended constructs.

        I led the development of **SIBling**, which distinguishes Sentiment, Intensity and Breadth, and **LSC-Eval**, which tests methods using controlled synthetic changes. I also co-developed **SenseRel** and the **mental health stigma benchmark**, which support evaluation against human judgments and annotations.

        For complex linguistic and psychological constructs, our measures are imperfect estimates. I use theory, human judgments and controlled comparisons to identify sources of measurement error, reduce them where possible, and assess uncertainty. **Interpretability matters:** the goal is to make clear what a result captures and which inferences it can support.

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

        I study how the meanings, connotations and uses of mental health terms change across contexts and over time, including *trauma*, *mental illness*, *ADHD* and *schizophrenia*. Historical semantics and psychological theories of concept creep guide which forms of change I examine and how I interpret them.

        **Theory guides both measurement and interpretation.** For example, horizontal concept creep involves extension to new kinds of phenomena or contexts. I examine whether a wider range of linguistic contexts supports that interpretation, including cases where the dominant sense remains stable.

        I use these distinctions to draw theory-guided inferences about cultural change, examining the evidence for claims about normalization, pathologization and concept creep.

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

        My collaborative work examines **mental health stigma**, **gendered dehumanization in online communities**, and **lay definitions of the common good**. These studies connect substantive psychological questions with corpus analysis, human annotation and model evaluation. My broader interests include **gender stereotype content** and how stereotypes are expressed in language.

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
