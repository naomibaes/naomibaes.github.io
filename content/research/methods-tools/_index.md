---
title: Computational Methods & Evaluation
---
**Do our computational methods measure what we intend them to measure?**

I develop and evaluate computational approaches to meaning, linking measures to clearly defined linguistic and psychological constructs. I treat **method development and construct validation as parallel, iterative processes**.

This matters when computational results are used to test theories or draw real-world inferences. For constructs that cannot be observed directly, measurements are fallible estimates. I use theory, human judgments, annotated data and controlled comparisons to identify sources of error, reduce them where possible, and assess uncertainty. New evidence can require revising both the method and the way the construct is operationalised.

**Interpretability** means making clear which aspects of meaning a measure captures and which interpretations its output can support. For example, SIBling combines distributional information with human valence and arousal ratings to distinguish affective dimensions of change. It also uses contextualized embeddings to measure semantic breadth, linking linguistic accounts of generalization and specialization with psychological research on concept creep.

## Questions guiding this stream

- Can methods distinguish changes in emotional connotation, contextual breadth and sense prevalence?
- How sensitive are different measures to controlled changes in synthetic data?
- How closely do model outputs align with human judgments and annotations?
- Which theoretical inferences are supported by a measure, and which alternative explanations remain?
- How do measurement error and uncertainty vary across corpora, annotation decisions and model choices?

## Methods and benchmarks

<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 1rem; margin-top: 1.4rem;">

<div style="border: 1px solid #e5e7eb; border-radius: 0.8rem; padding: 1rem; background: transparent;">
<h3 style="margin-top: 0;">SIBling</h3>
<p>A multidimensional framework for measuring semantic change across <strong>Sentiment</strong>, <strong>Intensity</strong>, and <strong>Breadth</strong>.</p>
<p style="font-size: 0.95rem;">Useful for studying broadening, emotional intensification, evaluative shift, concept creep, and changing mental health language.</p>
<p><a href="/publication/journal-article_2024_acl_sibling/">Paper</a> &middot; <a href="https://github.com/naomibaes/lexical_semantic_change_framework">Code</a></p>
</div>

<div style="border: 1px solid #e5e7eb; border-radius: 0.8rem; padding: 1rem; background: transparent;">
<h3 style="margin-top: 0;">LSC-Eval</h3>
<p>An evaluation framework for testing whether semantic change methods detect specific kinds of change under controlled conditions.</p>
<p style="font-size: 0.95rem;">Useful for method evaluation, synthetic diachronic corpora, benchmarking, and interpretable NLP.</p>
<p><a href="/publication/journal-article_2025_acl-findings/">Paper</a> &middot; <a href="https://github.com/naomibaes/LSCD_method_evaluation">Code</a></p>
</div>

<div style="border: 1px solid #e5e7eb; border-radius: 0.8rem; padding: 1rem; background: transparent;">
<h3 style="margin-top: 0;">Sense tracking</h3>
<p>A threshold-calibrated pipeline for estimating how the prevalence of a word's senses changes across historical corpora.</p>
<p style="font-size: 0.95rem;">Useful for distinguishing contextual change from shifts in literal, metaphorical, or diagnostic senses.</p>
<p><a href="/publication/workshop-paper-2026_sense-prevalence/">Project</a></p>
</div>

<div style="border: 1px solid #e5e7eb; border-radius: 0.8rem; padding: 1rem; background: transparent;">
<h3 style="margin-top: 0;">SenseRel</h3>
<p>I co-led the development of SenseRel to test whether models recognise how word meanings are related and how their emotional associations differ.</p>
<p><a href="/publication/journal-article_2026_acl-main/">Paper and research-visit context</a></p>
</div>

<div style="border: 1px solid #e5e7eb; border-radius: 0.8rem; padding: 1rem; background: transparent;">
<h3 style="margin-top: 0;">Benchmarks for model evaluation</h3>
<p>I co-led the development of the Mental Health Stigma Types Benchmark for evaluating how well models recognise stigma in online communication. I also annotated Romanian examples for BRIGHTER and co-led the Australian English component of SemEval 2026 Task 7.</p>
<p><a href="/publication/journal-article_2026_aacl-main/">Stigma benchmark</a> &middot; <a href="/publication/brighter-2025/">BRIGHTER</a> &middot; <a href="/publication/semeval-2026-task-7/">SemEval Task 7</a></p>
</div>

<div style="border: 1px solid #e5e7eb; border-radius: 0.8rem; padding: 1rem; background: transparent;">
<h3 style="margin-top: 0;">Substantive applications</h3>
<p>I apply these methods to socially important language, including mental health concepts, schizophrenia-related discourse, dehumanization, stigma, and contested social categories.</p>
<p style="font-size: 0.95rem;">These applications use computational tools to examine socially important patterns in language at scale.</p>
<p><a href="/research/mental-health-language/">Mental health</a> &middot; <a href="/research/social-meaning/">Social meaning</a></p>
</div>

</div>

{{< presentation-list topic="semantic-change" >}}
