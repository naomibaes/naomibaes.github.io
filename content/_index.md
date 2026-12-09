---
# Leave the homepage title empty to use the site title
title: "Naomi Baes"
date: 2025-04-05
type: landing

design:
  # Default section spacing
  spacing: "2rem"

sections:
  - block: resume-biography-3
    content:
      # Choose a user profile to display (a folder name within content/authors/)
      username: admin
      text: |
        I am a PhD researcher at the University of Melbourne, working at the intersection of social psychology, natural language processing, and computational social science.

        I build tools to measure how word meanings change and apply them to mental health and socially contested language. My research traces how concepts such as *trauma* and *schizophrenia* shift across scientific writing, news media, and general language.

        <details>
        <summary>Read my full biography</summary>

        <p>Words like <em>trauma</em>, <em>mental illness</em>, and <em>schizophrenia</em> do not stay still. Their meanings shift as concepts move across scientific writing, news media, and general language. These shifts matter because the meanings attached to socially important terms shape how distress, disorder, harm, identity, and social categories are understood, labeled, and responded to.</p>

        <p>I build computational tools to measure this kind of change systematically — and to study semantic change more broadly. My frameworks, <strong>SIBling</strong> and <strong>LSC-Eval</strong>, are designed to detect and evaluate specific kinds of semantic change across domains: whether a word is broadening in scope, gaining emotional intensity, or shifting in evaluative tone. My PhD applies these tools to mental health terms, tracing how words like <em>schizophrenia</em> have changed in use, context, and association over decades of historical text — and what those shifts reveal about how psychological categories are represented and debated in culture. The methods are computational, but the questions are substantive.</p>

        <p>Most recently, I collaborated with Change is Key! (Riksbankens Jubileumsfond) to develop <strong>SenseRel</strong>, a benchmark for evaluating how well language models capture meaning relations at the sense level. I am a PhD researcher at the University of Melbourne working at the intersection of social psychology, natural language processing, and computational social science, supported by the Australian Government Research Training Program Scholarship and ARC-funded Concept Creep research funding.</p>

        </details>
      # Show a call-to-action button under your biography? (optional)
      button:
        text: CV
        url: /resume.pdf
    design:
      css_class: dark homepage-bio
      spacing:
        padding: ["2rem", "0", "2rem", "0"]
      background:
        color: black
        image:
          # Add your image background to assets/media/.
          filename: stacked-peaks.svg
          filters:
            brightness: 0.7
          size: cover
          position: center
          parallax: false

  - block: markdown
    id: research
    content:
      title: Research
      text: |
        <div class="homepage-research-grid">
          <div class="homepage-research-card">
            <h3>Methods &amp; tools</h3>
            <p>Frameworks and benchmarks for interpretable semantic change: <strong>SIBling</strong>, <strong>LSC-Eval</strong>, and <strong>SenseRel</strong>.</p>
            <p><a href="/research/methods-tools/">Explore methods &amp; tools</a></p>
          </div>
          <div class="homepage-research-card">
            <h3>Mental health</h3>
            <p>How psychological concepts change in meaning, severity, and use across scientific writing, news media, and general language.</p>
            <p><a href="/research/mental-health-language/">Explore mental health research</a></p>
          </div>
          <div class="homepage-research-card">
            <h3>Social meaning</h3>
            <p>Computational studies of dehumanization, stigma, identity language, and social evaluation in contested discourse.</p>
            <p><a href="/research/social-meaning/">Explore social meaning</a></p>
          </div>
        </div>

        <div class="homepage-section-link"><a href="/research/">Explore all research</a> · <a href="/resources/">Code, data, and benchmarks</a></div>
    design:
      columns: 1
      css_class: research-overview-wide homepage-compact
      spacing:
        padding: ["2rem", "0", "1rem", "0"]

  - block: markdown
    content:
      title: Highlights
      text: |

        - **Research uptake:** SIBling has been applied and extended to track semantic change in Japanese economic news and mental health concepts.
        - **Community leadership:** Program Chair for [LChange’26](https://www.changeiskey.org/event/2026-eacl-lchange/) and Australian English co-lead for SemEval 2026 Task 7.
        - **Research support:** Australian Government Research Training Program Scholarship, Change is Key! internship, and ARC Concept Creep funding.

        <details class="homepage-highlights-details">
        <summary>More on contributions, uptake, and recognition</summary>

        - **SIBling — reusable framework for measuring semantic change:** Lead author, [**ACL 2024 Main**](https://naomibaes.github.io/publication/journal-article_2024_acl_sibling/). Introduced a multidimensional framework and toolkit for measuring semantic change across **Sentiment, Intensity, and Breadth**. **Impact:** provides a way to distinguish broadening, emotional intensification, and evaluative shift rather than collapsing them into a single change score. **Uptake:** applied and extended in [computational linguistics](https://www.changeiskey.org/event/2026-eacl-lchange/slides/18.pdf) to track semantic change in Japanese economic news, and in social psychology to study concept creep in mental health concepts. [[paper](https://aclanthology.org/2024.acl-long.76/) · [code](https://github.com/naomibaes/lexical_semantic_change_framework)]

        - **LSC-Eval — controlled evaluation for semantic change methods:** Lead author, [**ACL Findings 2025**](https://naomibaes.github.io/publication/journal-article_2025_acl-findings/). Developed an evaluation framework using LLM generated diachronic synthetic corpora to test whether methods detect specific dimensions of semantic change. **Impact:** helps researchers evaluate not only whether a method detects change, but what kind of change it is sensitive to. [[paper](https://aclanthology.org/2025.findings-acl.570/) · [code](https://github.com/naomibaes/LSCD_method_evaluation)]

        - **SenseRel — benchmark for sense-level semantic relations:** Joint first author, [**ACL 2026 Main**](https://naomibaes.github.io/publication/journal-article_2026_acl-main/). Co-developed a gold standard benchmark for testing whether AI language models represent both referential and evaluative relations between word senses. **Impact:** connects denotational relations such as metaphor and metonymy with connotational dimensions such as valence and arousal. Developed during my Change is Key! research [internship](https://www.changeiskey.org/post/25-08-04-naomi-visit/). [[paper](https://www.changeiskey.org/publication/2026-acl/2026.acl.pdf)]

        - **Research leadership and community contribution:** Served as Program Chair for [**LChange’26**](https://www.changeiskey.org/event/2026-eacl-lchange/), the 6th International Workshop on Computational Approaches to Language Change, and as an Australian English co-lead for **SemEval 2026 Task 7**, contributing to a multilingual and multicultural shared task spanning 33 language–culture pairs. I have also trained research assistants and supported NLP-focused Psychology Honours research. 

        - **Computational social science applications:** Lead author, [**ICWSM 2026**](https://naomibaes.github.io/publication/journal-article_2026_icwsm/). Studied how women are dehumanized compared to men in incel discourse across five dimensions: *negative evaluation, moral disgust, animal likeness, mind denial, and agency denial*. **Impact:** extends my broader interest in interpretable language measurement to harmful online communication and socially contested discourse. [[paper](https://ojs.aaai.org/index.php/ICWSM/article/view/42632) · [code](https://github.com/lraszewski/words-against-women)]

        - **International research visibility:** Presented work on computational methods for tracking meaning change in the mental health domain at [Utrecht University](https://naomibaes.github.io/talks/nltp_lab_2025/), the [University of Gothenburg](https://naomibaes.github.io/talks/conceptual_change_2025/), and the [National Research Council Canada](https://naomibaes.github.io/talks/nrc_2025/) — spanning the Netherlands, Sweden, and Canada.

        - **Awards and research support:** Australian Government Research Training Program Scholarship; Change is Key! international research internship; ARC Concept Creep dissemination funding; University of Melbourne Hallmark Research Initiative support for Fighting Harmful Online Communication.

        </details>

        <div style="text-align: center; margin-top: 1.2rem;">
          <a href="/updates/" style="display: inline-block; padding: 0.45rem 0.85rem; border: 1px solid #d1d5db; border-radius: 0.45rem; text-decoration: none; font-size: 0.9rem; font-weight: 400;">
            See all updates
          </a>
        </div>

    design:
      columns: 1
      css_class: research-overview-wide homepage-compact
      spacing:
        padding: ["2rem", "0", "2rem", "0"]

  - block: collection
    id: papers
    content:
      title: Featured Work
      filters:
        folders:
          - publication
        featured_only: true
    design:
      view: article-grid
      columns: 2
      css_class: homepage-collection

  - block: markdown
    content:
      title: ''
      text: |
        <div style="text-align: center; margin-top: 0; margin-bottom: 0;">
          <a href="/publication/" style="display: inline-block; padding: 0.45rem 0.85rem; border: 1px solid #d1d5db; border-radius: 0.45rem; text-decoration: none; font-size: 0.9rem; font-weight: 400;">
            See all papers
          </a>
        </div>
    design:
      columns: 1
      spacing:
        padding: ["0", "0", "1rem", "0"]

  - block: collection
    id: talks
    content:
      title: Selected Presentations
      filters:
        folders:
          - talks
        featured_only: true
    design:
      view: article-grid
      columns: 2
      css_class: homepage-collection
      spacing:
        padding: ["2rem", "0", "0", "0"]

  - block: markdown
    id: invited-talks
    content:
      title: ""
      subtitle: ""
      text: |
        <hr style="margin: 0 auto 1.6rem auto; max-width: 520px;">

        <div style="text-align: center; margin-top: 0; margin-bottom: 0;">
          <div style="font-size: 0.7rem; text-transform: uppercase; letter-spacing: 1.5px; color: #777; font-weight: 600; margin-bottom: 0.8rem;">
            Invited Talks
          </div>
          <div style="display: flex; justify-content: center; align-items: center; gap: 1.4rem; flex-wrap: wrap; width: 100%; max-width: 620px; margin: 0 auto;">
            <img src="/media/logos/utrecht-university.svg" alt="Utrecht University" style="max-height: 32px; max-width: 135px; object-fit: contain; opacity: 0.82;">
            <img src="/media/logos/university-of-gothenburg.svg" alt="University of Gothenburg" style="max-height: 46px; max-width: 95px; object-fit: contain; border-radius: 4px; opacity: 0.85;">
            <img src="/media/logos/nrc-canada.jpg" alt="National Research Council Canada" style="max-height: 26px; max-width: 165px; object-fit: contain; opacity: 0.82;">
          </div>
        </div>
    design:
      columns: '1'
      spacing:
        padding: ["0", "0", "0", "0"]

  - block: markdown
    content:
      title: ''
      text: |
        <div style="text-align: center; margin-top: 0; margin-bottom: 0;">
          <a href="/talks/" style="display: inline-block; padding: 0.45rem 0.85rem; border: 1px solid #d1d5db; border-radius: 0.45rem; text-decoration: none; font-size: 0.9rem; font-weight: 400;">
            See all presentations
          </a>
        </div>
    design:
      columns: 1
      spacing:
        padding: ["0", "0", "0.5rem", "0"]

  - block: markdown
    content:
      title: Research Ethos
      text: |
        Much of my work begins with a measurement problem: existing methods for detecting semantic change often conflate distinct kinds of shift — broadening is not the same as softening or acquiring negative associations, yet most approaches treat these as one phenomenon. I believe getting measurement to approximate the construct as closely as possible is not a technical detail but a substantive one; imprecise tools produce imprecise claims about how language and culture change. SIBling, LSC-Eval, and SenseRel all emerged from this concern — frameworks designed to make semantic change research more interpretable, more evaluable, and more honest about what is and isn't being measured.
    design:
      columns: 1
      css_class: research-overview-wide homepage-compact
      spacing: 
        padding: ["2rem", "0", "2rem", "0"]

---
