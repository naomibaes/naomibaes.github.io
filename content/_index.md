---
# Homepage landing-page sections. The biography above comes from content/authors/admin/index.md.
title: "Naomi Baes"
date: 2025-04-05
type: landing

design:
  spacing: "3rem"

sections:
  - block: resume-biography-3
    content:
      username: admin
      text: ""
      # CV button withheld pending approval of the reviewed replacement PDF.
    design:
      css_class: dark
      background:
        color: black
        image:
          filename: stacked-peaks.svg
          filters:
            brightness: 0.7
          size: cover
          position: center
          parallax: false


  - block: markdown
    content:
      title: ""
      text: |
        <h2>Recent highlights</h2>

        - **2026** — Co-investigator on [MindShift](/awards/#competitive-grants--team-funding), a project awarded **SEK 5.73 million** by Riksbankens Jubileumsfond for 2027–2029.
        - **November 2026** — [Automatic Evaluation of Mental Health Stigma in Online Communication](/publication/journal-article_2026_aacl-main/) published at AACL 2026. Research funded by the University of Melbourne's [Hallmark Research Initiative](/awards/#competitive-grants--team-funding).
        - **October 2026** — Joined [Professor Lea Frermann's Cognition and Communication Lab](https://uni-tuebingen.de/en/research/core-research/cluster-of-excellence-machine-learning/research/research/cluster-research-groups/professorships/general-and-computational-linguistics/) at the University of Tübingen as a postdoctoral researcher in Computational Social Science & NLP.
        - **September 2026** — PhD conferred by the University of Melbourne. [Thesis](https://minerva-access.unimelb.edu.au/items/bfe863d5-96c5-424c-875d-96cf27ce25cd).

        [All updates](/updates/) · [Awards, funding & academic service](/awards/)
    design:
      columns: 1
      css_class: research-overview-wide
      spacing:
        padding: ["1rem", "0", "1rem", "0"]

  - block: markdown
    content:
      title: ""
      text: |
        <h2>Teaching and mentoring</h2>

        I have taught Natural Language Processing workshops for Master of Business Analytics students at Melbourne Business School, supported the NLP components of two Psychology Honours projects, and trained three research assistants in corpus construction and NLP workflows.
    design:
      columns: 1
      css_class: research-overview-wide
      spacing:
        padding: ["1rem", "0", "1rem", "0"]

  - block: collection
    id: papers
    content:
      title: Featured publications
      count: 4
      sort_by: featured_order
      sort_ascending: true
      filters:
        folders:
          - publication
        featured_only: true
    design:
      view: article-grid
      columns: 2

  - block: markdown
    content:
      title: ""
      text: |
        <div style="text-align: center; margin-top: 0.5rem;">
          <a href="/publication/">View all publications</a>
        </div>
    design:
      columns: 1
      spacing:
        padding: ["0", "0", "0.5rem", "0"]
---
