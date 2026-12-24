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

        **How does language change over time, and what can these changes tell us about society and culture?**

        I develop and evaluate computational approaches to study changes in word meaning and language use, with a particular focus on mental health. For example, I have investigated whether *trauma* has come to describe less severe experiences and how representations of *ADHD* have changed in US news coverage.

        <details class="category-panel" id="methods" data-research-stream="methods">
        <summary><h2>Computational Methods &amp; Evaluation</h2></summary>

        **Do our computational methods measure what we intend them to measure?**

        {{< research-figure id="methods" >}}

        **Method development and construct validation go hand in hand.** A word can appear in new contexts without acquiring a new meaning. I use linguistic and psychological theory, human judgements and controlled comparisons to test whether a measure can tell these changes apart.

        I led the development of **[SIBling](/resources/#sibling-method)** to track changes in emotional tone, intensity and breadth of meaning. I then led the development of **[LSC-Eval](/resources/#methods)** to test whether methods can detect changes we deliberately introduce into historical texts.

        I co-led **[SenseRel](/publication/journal-article_2026_acl-main/)** to test whether models recognise relationships between word meanings. When model predictions diverge from human judgements, I ask what the model picked up and which conclusions the evidence supports.

        [Methods and tools in detail](/research/methods-tools/) · [Papers in this stream](/publication/#methods)

        </details>

        <details class="category-panel" id="language-culture" data-research-stream="language-culture">
        <summary><h2>Language Change &amp; Cultural Change</h2></summary>

        **How do mental health concepts change in meaning, and what can we infer about cultural change?**

        {{< research-figure id="language" >}}

        **Theory guides both measurement and interpretation.** I draw on historical semantics and the psychological theory of *concept creep* to study how people use terms such as *trauma*, *mental illness*, *ADHD* and *schizophrenia* over time.

        For example, *trauma* can broaden in two ways. It can describe new kinds of experiences, or it can extend to less severe experiences of a familiar kind. To distinguish these possibilities, I examine both the range of contexts in which the word appears and the severity of the language around it.

        I use these distinctions to investigate when a change in language supports claims about cultural change, such as a growing tendency to describe everyday experiences in medical terms.

        [Language and cultural change in detail](/research/mental-health-language/) · [Papers in this stream](/publication/#language-culture)

        </details>

        <details class="category-panel" id="cognition-communication" data-research-stream="cognition-communication">
        <summary><h2>Cognition &amp; Communication</h2></summary>

        **How are social judgments, stereotypes and shared understandings expressed in language?**

        {{< research-figure id="cognition" >}}

        **The words people use can reveal their attitudes, but context matters.** Someone describing discrimination can express distress without endorsing a stereotype. This distinction matters when we ask a model to recognise stigma.

        I co-led the development of the [Mental Health Stigma Types Benchmark](/publication/journal-article_2026_aacl-main/) to test how well models recognise different forms of stigma in online conversations and news. We found that negative language alone is an unreliable guide to stigma.

        My wider collaborations examine [how people in incel forums dehumanise women and men](/publication/journal-article_2026_icwsm/) and how people define the common good.

        [Cognition and communication in detail](/research/social-meaning/) · [Papers in this stream](/publication/#cognition-communication)

        </details>
    design:
      columns: 1
      css_class: research-overview-wide research-stream-illustrated stream-overview
      spacing:
        padding: ["1.5rem", "0", "0"]
  - block: markdown
    id: data-approach
    content:
      title: ""
      text: |
        <h2>Studying society and culture through language</h2>

        I study scientific abstracts, historical books, news, online discussions and survey responses. I combine statistical analysis with natural language processing and share [code and datasets](/resources/) so others can examine and reuse the methods.

        Our [SIBling study](https://aclanthology.org/2024.acl-long.76/) analysed about 501 million words of general English. Our [study of dehumanisation](https://ojs.aaai.org/index.php/ICWSM/article/download/42632/50192) examined 10.3 million forum posts.

        {{< sib-demo >}}
    design:
      columns: 1
      css_class: research-overview-wide research-data-callout
      spacing:
        padding: ["1.5rem", "0", "1.5rem"]
  - block: markdown
    content:
      title: ""
      text: |
        <h2>Developing directions</h2>

        <h3>Diachronic framing</h3>

        **How does news coverage frame societal issues differently over time?**

        {{< research-figure id="framing" >}}

        Building on my [work on word meanings](/publication/workshop-paper-2026_sense-prevalence/), I am exploring how the media portray public issues and social groups over time. I am interested in how shifts in these portrayals relate to cultural change and the way people think.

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

        As a co-investigator on **[MindShift](https://mindshiftresearch.github.io/)** (2027–2029), I will study how psychiatric terms are used and interpreted across clinical and everyday contexts, including whether language models can recover their intended meanings and emotional significance, and the implications for human-AI interaction.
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

        I served as a Program Chair for LChange’26 and co-led the Australian English component of SemEval 2026 Task 7. [Leadership, funding and service](/awards/)


    design:
      columns: 1
      css_class: research-overview-wide
---
