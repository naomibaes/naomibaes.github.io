---
talk_group: posters
title: 'LSC-Eval: A General Framework to Evaluate Methods for Assessing Dimensions of Lexical Semantic Change Using LLM-Generated Synthetic Data'

event: "The 63rd Annual Meeting of the Association for Computational Linguistics"
event_url: "https://2025.aclweb.org/"

location: The Austria Center Vienna
address:
  street: ''
  city: 'Vienna'
  region: ''
  postcode: ''
  country: 'Austria'

summary: "Poster presented at ACL 2025. An evaluation framework that generates historical synthetic benchmark datasets for testing whether semantic change methods are sensitive to detecting the kinds of change they claim to measure."

abstract: "Lexical Semantic Change (LSC) provides insight into cultural and social dynamics. Yet, the validity of methods for measuring different kinds of LSC remains unestablished due to the absence of historical benchmark datasets. To address this gap, we propose LSC-Eval, a novel three-stage general-purpose evaluation framework to: (1) develop a scalable methodology for generating synthetic datasets that simulate theory-driven LSC using In-Context Learning and a lexical database; (2) use these datasets to evaluate the sensitivity of computational methods to synthetic change; and (3) assess their suitability for detecting change in specific dimensions and domains. We apply LSC-Eval to simulate changes along the Sentiment, Intensity, and Breadth (SIB) dimensions, as defined in the SIBling framework, using examples from psychology. We then evaluate the ability of selected methods to detect these controlled interventions. Our findings validate the use of synthetic benchmarks, demonstrate that tailored methods effectively detect changes along SIB dimensions, and reveal that a state-of-the-art LSC model faces challenges in detecting affective dimensions of LSC. LSC-Eval offers a valuable tool for dimension- and domain-specific benchmarking of LSC methods, with particular relevance to the social sciences." 

# Talk start and end times.
#   End time can optionally be hidden by prefixing the line with `#`.
date: '2025-07-28T07:43:00Z'
#date_end: ''
all_day: true

# Schedule page publish date (NOT talk date).
publishDate: '2025-07-28T07:43:00Z'

authors:
  - admin
  - Raphaël Merx
  - Nick Haslam
  - Ekaterina Vylomova
  - Haim Dubossarsky

tags:
  - Lexical Semantic Change
  - Computational Social Science
  - Natural Language Processing
  - Concept Creep
  - Mental Health
  - Cultural Trends
  - NLP

# Is this a featured talk? (true/false)
featured: false

image:
  caption: ''
  focal_point: 'Smart'

url_pdf: 'https://aclanthology.org/2025.findings-acl.570/'
url_code: https://github.com/naomibaes/LSCD_method_evaluation

url_slides: slides.pdf

url_video: ''
url_project: ''
url_poster: 'https://bsky.app/profile/naomibaes.bsky.social/post/3luy2bzqd2s2u'
url_source: ''

# Markdown Slides (optional).
#   Associate this talk with Markdown slides.
#   Simply enter your slide deck's filename without extension.
#   E.g. `slides = "example-slides"` references `content/slides/example-slides.md`.
#   Otherwise, set `slides = ""`.
slides: ""

# Projects (optional).
#   Associate this post with one or more of your projects.
#   Simply enter your project's folder or file name without extension.
#   E.g. `projects = ["internal-project"]` references `content/project/deep-learning/index.md`.
#   Otherwise, set `projects = []`.
projects:
- synthetic-LSC_pipeline


presentation_type: Conference poster and presentation slides
presenters:
- Naomi Baes
show_paper_link: true
related_publications:
- publication/journal-article_2025_ACL-Findings
related_resources:
- project/synthetic-LSC_pipeline
- resources/LSC-Eval
- resources/synthetic_SIB
url_dataset: https://github.com/naomibaes/Synthetic-LSC_pipeline
presentation_source:
  slideshare_url: https://www.slideshare.net/slideshow/lsc-eval-a-general-framework-to-evaluate-methods-for-assessing-dimensions-of-lexical-semantic-change-using-llm-generated-synthetic-data/282770740
  slideshare_id: '282770740'
  retrieved: '2026-12-09'
  upload_date: 2025-08-29 05:45:39 UTC
  public_status: verified-public
  original_website_record: true
  notes: []
  pdf:
    source_filename: acl2025find-2227-final-250829054539-35dfea6e.pdf
    sha256: aa054f29345cc49f411f1140b4f207aeb89129c40f565e9207c12709231ee3c6
    bytes: 3063491
    pages: 31
    public_match: All page counts and title slides match; full-page text compared to public transcripts
event_short: ACL 2025
---
{{< presentation-details >}}
