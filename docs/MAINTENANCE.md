# Website maintenance

The website uses Hugo Blox, Hugo extended **0.136.5**, Go modules and GitHub Pages. Start with [AGENTS.md](../AGENTS.md); [AUDIT.md](AUDIT.md) records the initial evidence and backlog. This workflow does not change hosting or academic categories.

## Safe development and review

1. Fetch origin and inspect status, branch history and existing PRs. Use a fresh codex/<task> branch in a separate worktree from origin/main. Never repurpose the preserved streamline-homepage branch; it predates the current biography.
2. Record the request, evidence and acceptance criteria. Separate factual/positioning decisions from technical changes.
3. Make the smallest coherent change, preserving existing URLs. Review staged diff, run validation, and open a draft PR to main. Include before/after screenshots for design work and sources for academic claims.
4. Naomi reviews the draft and approves substantive decisions. Never merge or deploy automatically. Main pushes already trigger the existing Pages workflow. Manual deploy previews may also publish content: do not invoke them without approval.

## Local checks

Use Python 3.12 and Go (CI pins 1.23.2), plus Hugo extended 0.136.5. CI installs Node 22 and Pagefind 1.3.0 for search validation. PowerShell:

```powershell
python -m pip install -r scripts/requirements.txt
python -m unittest discover -s scripts/tests -v
$env:HUGO_ENVIRONMENT = 'production'
$env:HUGO_BUILD_WRITESTATS = 'false'
$env:HUGO_RESOURCEDIR = '.maintenance-build/resources'
hugo --minify --destination .maintenance-build --baseURL https://naomibaes.github.io/
npx --yes pagefind@1.3.0 --site .maintenance-build
python scripts/validate_site.py
python scripts/validate_site.py --external --report .maintenance-reports/external.json
```

On POSIX use `export HUGO_ENVIRONMENT=production HUGO_BUILD_WRITESTATS=false HUGO_RESOURCEDIR=.maintenance-build/resources` before the same commands. Build from a clean output directory when changing/removing URLs; remove only the resolved .maintenance-build path in this checkout, then rebuild. Output and reports are ignored; do not build into tracked public/ or commit generated resources.

The validator parses YAML source, checks required publication fields, field shapes and dates, exact normalized title/DOI duplicates, generated href/src/srcset/poster destinations and HTML fragments. It resolves same-site absolute URLs locally, so link checks do not accidentally test the old live site. File names are compared case-sensitively even on Windows. Pagefind paths are checked by the separate CI asset step. It does not execute JavaScript, check CSS URLs, fuzzy duplicate titles, external fragments, scholarly correctness, accessibility conformance, or citation-file equivalence.

The baseline contains 30 existing issues at initial audit. CI fails on new issues and any duplicate group; the report always includes the full backlog and resolved baseline entries. Remove resolved baseline entries in the fixing PR. `--write-baseline` is an explicit bootstrap/review tool, never a routine fix. DOI absence is a verification task, not proof a DOI exists; document verified non-availability before accepting a narrow exception.

External checks deduplicate rendered HTTP(S) links and use bounded parallel GET requests. 404/410 fail; 403/429, timeouts, certificate failures and other server errors are reported for manual review. They are opt-in to avoid flaky PR gates. Review redirects and full reports; a 200 response can still be a soft 404, login page, or wrong paper.

## Reusable content intake

Use the Website content update issue form or provide the same fields in chat: type, verified title/date/status, primary source, contribution, canonical existing page, related pages and approval questions. AI prepares the draft and PR; Naomi supplies only missing facts and approves decisions. Never create placeholder achievements.

| Type | Canonical location and minimum evidence | Reuse and checks |
| --- | --- | --- |
| Publication | Existing bundle in content/publication/<stable-slug>/index.md, or new lowercase hyphenated slug. Primary publisher/ACL/DOI record; exact title, ordered authors, date, venue, CSL publication_types list, abstract, DOI if available and paper/code/data links. | Keep one page when a preprint becomes published; update status/links. Verify equal-contribution notes. Use admin for Naomi in new records; preserve coauthors. Attach cite.bib only after checking against the same source. Avoid renaming legacy slugs. |
| Research project | content/project/<slug>/index.md; verified title, dates/status, collaborators, aims and own role; links to publications/software. | Explain the research question and contribution once. Distinguish planned aims from results. Do not select a provisional stream without approval. |
| Award or funding | content/awards/_index.md; official announcement, date, awarding body, individual vs team attribution, currency/amount and role if disclosed. | Link a short update to the canonical awards section; do not repeat funding detail in multiple biographies. Do not imply team awards are personal wins. |
| Invited talk | content/talks/<slug>/index.md; host/event evidence, exact title, time with timezone, location/remote, invited vs conference status, abstract/summary and slides/video if public. | Set date_end and all_day correctly. Link the related paper/project; record who presented. Retain old event URLs even after events pass. |
| News | Brief dated entry in content/updates/_index.md (current chronological ledger). | Link the canonical publication/talk/award. Do not add a second full record under content/news/ for the same event. Keep existing news URLs intact; migration needs a separate redirect plan. |
| Software, data or benchmark | content/resources/<slug>/index.md; repository/archive URL, purpose, related paper, license and version/DOI if verified. | Reuse tags benchmark, code, dataset or script as appropriate so existing collections discover it. Cross-link rather than duplicate project descriptions; verify install/use documentation upstream. |

Copy a structurally valid adjacent bundle for the content type, remove all template examples and replace every factual field from evidence. New pages may be draft: true until facts are confirmed; validate with a separate --buildDrafts preview as well as production. Keep date (academic/event date) distinct from publishDate (website visibility). Do not infer publication dates from folder names.

### Bibliography and import policy

Curated publication bundles are the display source for now. publications.bib and individual cite.bib files need a separate reconciliation before they can become a reliable single source. The existing importer opens a PR when publications.bib changes on main; inspect every generated path and metadata diff before any merge. This change makes importer PRs draft. Never import directly into main or allow generated slugs to duplicate existing bundles. A future safe importer should match DOI first, normalized title second, and preserve the original bundle path and manually curated links.

## Monthly health audits (configured; active after merge)

The validation workflow runs at 07:17 UTC on the first day of each month, after this PR reaches the default branch. Each scheduled run builds Hugo, generates search, validates metadata/internal links and performs external checks. The job summary lists exact findings, source pages and next actions; the website-validation artifact retains JSON and Markdown reports for 30 days. A failed build also produces an actionable summary.

No issues, comments, email integrations or chat automations are created. One workflow and its concurrency group avoid parallel report runs for the same ref; external URL checks are deduplicated by the validator. GitHub's normal Actions notification preferences control failure notifications. Existing baseline debt is displayed, never hidden. Quarterly academic/design review remains a recommendation requiring a separate request. No merges or deployments occur in the audit.

## Repository map

- content/authors/admin/index.md: canonical biography, role and affiliation.
- content/_index.md and content/research/: homepage and current research framing.
- content/publication/, talks/, project/, resources/: academic bundles.
- content/updates/_index.md and awards/_index.md: manually curated ledgers; content/news/ contains older event pages.
- config/_default/: Hugo, menu, SEO, modules and appearance configuration.
- layouts/partials/hooks/head-end/: local presentation override.
- .github/workflows/publish.yaml: existing build/search/deploy on main; import-publications.yml: BibTeX-to-PR; updater-wip.yml: starter updater, inactive for this owner.
- public/, resources/_gen/ and hugo_stats.json: existing tracked generated artifacts. Retained unchanged; future cleanup needs a dedicated PR and build equivalence check.

## Presentations and posters

Follow [PRESENTATIONS.md](PRESENTATIONS.md) for the permanent intake path, source retrieval, canonical bundle resources, role/date conventions, public-release gate, export backlog and review evidence. [The presentation inventory](presentations/inventory.csv) is generated from canonical talk metadata; [SlideShare metadata](presentations/slideshare-metadata.json) preserves the retrieved original descriptions. Run `python scripts/presentation_intake.py` for read-only file matching, `python scripts/presentation_inventory.py` to refresh the inventory, and `python scripts/presentation_inventory.py --check` alongside the normal build/validator commands. Future additions should need only an exported PDF and a short instruction when event metadata already exists online.

## Navigation and content hierarchy

The main navigation is About, Research, Publications, Talks and Media. Preserve /resources/, /project/, /awards/ and /updates/ as accessible pages rather than deleting records to shorten navigation. Research contains concise links to the existing projects and the resource catalogue. About links to awards/funding/service; the homepage has four brief recent highlights and links to the full Updates archive. The CV is the comprehensive academic record; it does not replace these reader-facing website routes. The CV button remains withheld until its source is updated.

Update homepage highlights selectively from verified canonical records and keep the full chronology in Updates. The PhD highlight and biography link to the Minerva thesis record supplied by Naomi, with the highlight labelled Thesis. Browser verification on 9 December 2026 confirmed the title, author, year, public abstract and full-text embargo until 24 September 2028. Keep the completion seminar's May date distinct from September degree conferral. Do not copy long award/funding lists into the biography or homepage. Detailed awards, support and service remain on /awards/; no amounts or roles are removed as part of this navigation change. Research streams were subsequently aligned to Naomi’s requested names; see the research-stream section below.

## Research streams and publications

Draft alignment requested by Naomi: Computational Methods & Evaluation; Language Change & Cultural Change; Cognition & Communication (recommended over her alternative Social Cognition & Representations). Diachronic framing is described as a developing direction under language/cultural change; established semantic-change work is not retrospectively relabeled as framing research. Preserve the legacy research-page URLs. Existing papers have one primary research_stream to avoid duplicated list entries; methodological overlap is acknowledged in the introduction. Science of Science is an additional publication group, not a fourth headline research stream. Do not assign papers to Methods just because they use regression or quantitative analysis.

The privately supplied 2026 outputs plan is contextual evidence, not a current publication-status source or an instruction to publish draft work. It identifies additional public outputs missing from the curated publication list (including Academy fellowship, psychology’s institutional location, a clinical meta-analysis and BRIGHTER); verify publisher metadata and contributions before adding full records. Do not copy private planned/under-review work into the public site from that plan. The currently listed co-citation paper is grouped as Science of Science. Talks remain grouped by presentation format, independent of publication research streams.


Research stream accents use the same data-research-stream identifiers on Research headings, publication sections and publication navigation chips. Muted blue, plum and terracotta mark the three streams; ochre marks the additional Science of Science publication group. Keep body text and paper links in the standard palette, preserve text labels and focus outlines, and maintain separate light/dark contrast values in the head-end hook. Within publication entries, keep title, author/contribution, venue and attachment rows compact, with a larger gap between papers. Scope this spacing to .publication-entry and retain wrapping attachment links and expandable author lists. These visual refinements are prepared for review before publication.

## Collaborative-output reconciliation

Naomi supplied the current Scholar listing and publisher links. Include BRIGHTER and SemEval Task 7 as authored collaborative papers under Methods with full author order preserved and explicit contribution descriptions; leadership is not a criterion for inclusion. Proceedings belong in a separate editorial section with editors, not in the authored-paper author list. LChange publisher metadata has editors and no paper DOI; its editorial record is outside the publication validator’s research-paper schema. Primary BibTeX/Crossref fields are archived in docs/publications/collaborative-sources.json.

The stigma benchmark is primarily Methods & Evaluation, with a related-work cross-reference under Cognition & Communication. The institutional-location and Academy-fellowship studies sit with the co-citation study in Science of Science. The clinical meta-analysis remains outside this selected thematic list, without implying it is not a contribution; link the full Scholar record. Public-facing articles remain under Media. Do not copy all Scholar records or citation metrics into the selected list automatically.

Corpus descriptions name scientific article abstracts, news media, Google Books and general American English; COHA is historical American English and COCA is contemporary American English. Do not imply every paper uses every corpus. Do not retrofit these descriptions into abstracts or author-supplied study claims.

## Homepage featured papers

The homepage is curated rather than a newest-five feed. Exactly four papers are featured, in featured_order: SIBling, LSC-Eval, the mental health stigma benchmark and computational dehumanization. This draft selection foregrounds the signature framework, evaluation, benchmark contribution and substantive computational social science application. ADHD and SenseRel remain in the full Publications page; they are not removed from the portfolio. Keep count: 4 and sort_by: featured_order with ascending order. Propose changes to the selection for Naomi’s review rather than silently allowing a newer publication to replace a foundational one.

The local article-grid view preserves complete scientific figures in the homepage papers block (contain/Fit); other grids retain upstream behavior. Compare this small upstream override when upgrading Hugo Blox.

## Distinct roles for homepage, Research and Publications

The homepage introduces Naomi and shows recent highlights plus four curated papers. Avoid restoring separate long Research and Selected contributions blocks that repeat the bio and the research agenda before readers reach the evidence.

Research explains the questions connecting the three streams, specific contributions and the developing agenda. Its question/contribution paragraphs are not paper abstracts or a second bibliography. Keep leadership language precise (led SIBling/LSC-Eval; co-developed SenseRel and the stigma benchmark; contributor roles for shared benchmarks). Diachronic framing remains explicitly developing; MindShift remains a co-investigator role. Text-source details live here, while biography links to the research agenda. The old research detail routes and resource/project catalogues remain accessible.

Publications is the evidence record: grouped citations, full authorship, contribution labels and materials. Cross-links connect it to Research, but do not replicate the full lists on both pages. Repeating a recognisable framework name is useful; duplicating whole explanations and lists is not. The revised copy is a reviewable draft, not a new claim of research outcomes or independent programme funding.

## Research figures and attribution

Owner-supplied figures now illustrate the three streams and two developing directions: SIBling axes; the two-term schizophrenia time-series; the dehumanization framework; the duck–rabbit illusion for diachronic framing; and the MindShift logo beside its project description. The former stigma-flowchart candidate has been replaced. data/research_figures.yaml records original filenames, hashes and source links. Preserve originals and complete scientific figures. Raster thumbnails change size/format only; each figure opens its unchanged source. Serve the static framing SVG directly, with its original aspect ratio. Figures sit beside text on desktop and above it on narrow screens.

Captions describe content and link its source study, without personal contribution disclaimers or implied conceptual ownership. If the stigma flowchart is reused in future, Naomi identified Alsa Wu as its creator and requested a small linked “Flowchart by Alsa Wu” credit; distinguish figure creation from taxonomy origination. The linked Pursuit article identifies her individual profile as https://pursuit.unimelb.edu.au/individuals/ms-alsa-wu (the profile blocked automated reading); her University of Melbourne MISTLab team bio corroborates identity. The current Research page uses the dehumanization image instead, so that flowchart credit is not attached to a different figure.

The Research wording updates (phenomena, corpus specificity, links to cultural shifts, natural language processing, human–AI interaction and science-of-science scope) are Naomi’s supplied revisions. Preserve them as author-approved wording. The duck–rabbit is an illustrative analogy for interpretation, not a result of the developing framing study.

The Research introduction explicitly connects psychology, linguistics and natural language processing, following Naomi's approved framing. Keep the contribution reciprocal: psychological and linguistic theory inform computational method design and evaluation, while computation enables substantive research at scale. The Methods stream gives SIBling's distributional semantics, human valence/arousal ratings and contextualized embeddings as concrete examples. Describe embeddings as measuring semantic breadth, linked to generalization/specialization and concept creep, without implying they directly classify linguistic change types. The language-change stream names historical semantics and concept creep. Distinguish corpus collocates from associations elicited from participants, and avoid blanket claims that a method directly captures cognitive representations.


## Publication dates and shared first authorship

Use `publication_date: YYYY-MM` with `publication_date_precision: month` when the publisher verifies only a publication month. The publication date helper displays that month on detail pages and cards without inventing a day. `date` and `publishDate` may retain the original website-record timestamps; page Open Graph creation metadata continues to describe the web page. The AACL-IJCNLP 2026 stigma paper was published in November after October acceptance. Keep these events distinct in Updates.

Aligned `authors` and `author_notes` lists remain the source of verified equal-contribution credit. The current shared-first-author records are the stigma benchmark (Baes/Kang), SenseRel (Cassotti/Baes/De Pascale), and the identity-first/person-first study (Kang/Baes/Wu). Preserve author order. The publication list marks these names with an asterisk and a shared-first-authorship legend; detail pages name the shared first authors. Do not infer this status for other papers. Compare `layouts/publication/single.html` with the upstream Blox single-page template on theme upgrades.

## CV and teaching content

Naomi will update her own CV. Keep the existing CV asset unchanged and the homepage download button withheld until she supplies an updated version. CV generation and replacement are outside this website PR.

Keep teaching and mentoring details in the CV for now, without a homepage section. A future teaching-materials page can be considered when Naomi has materials ready to share; no additional navigation item is being added now.


## Biography and research contribution wording

The profile distinguishes the Doctor of Philosophy (PhD) qualification from its research fields in social psychology, natural language processing and computational linguistics, in that order. Keep the academic training across international development studies, psychology and NLP. The doctoral paragraph and co-led SenseRel description come from Naomi's supplied and approved wording; preserve linked papers, supervisors and thesis. Shared first authorship is separately recorded in the publication metadata. The profile introduction foregrounds developing and evaluating NLP methods for linguistic, psychological and cultural change, integrating computational social science, computational linguistics and social psychology; Naomi removed the additional sentence about contributions to debates, tools and benchmarks. Keep the collaborative paragraph introduced by "Alongside this work", without restricting it to methodological work. Do not claim changes in policy, attitudes or wellbeing.

Collaborative examples distinguish referring expressions, stigma expressed in text and multidimensional dehumanizing language. The homepage's science-of-science example focuses on the Haslam/Baes Scientometrics study of bibliometric predictors of election to the Australian Academy of Science (10.1007/s11192-023-04870-8). The publisher reports differences after controlling a composite citation index; this is not evidence that discipline causes election outcomes. Cosmos coverage included an Academy response; do not imply the study caused institutional reform. Keep this as an additional contribution, rather than a fourth headline stream or a claim that Naomi independently processed all bibliometric data.

Research descriptions distinguish corpus patterns from effects on readers or psychological processes. Diachronic framing is developing; MindShift (2027-2029) retains its implications for human-AI interaction as a future research direction. Preserve the four curated featured papers and the separately maintained CV.


## Question-led research streams

The Research overview and detail pages organise existing work around three central questions: whether computational methods measure what is intended; how mental health concepts change in meaning and how cultural inferences are drawn; and how social judgments, stereotypes and shared understandings are expressed in language. Keep the existing stream names, colours, publication groups and URLs. The central question precedes its illustration so it remains visible first on mobile.

Use the studies and resources as evidence of how each question has been pursued, preserving leadership and collaborative contribution distinctions. Retain the concrete role of psychological/linguistic theory and human judgments in measurement. Mental health is a central empirical focus; methods and selected collaborations extend beyond it. These are research questions, not assertions that every study tests effects on readers or directly measures cognitive representations.

The streams do not imply separate funded grants or completed programmes. Diachronic framing remains developing, and MindShift retains its named co-investigator role, project period and prospective implications for human-AI interaction. Science-of-science work remains an additional collaborative contribution. Question wording and proposed positioning remain subject to Naomi's review before publication.


The Methods question is "Do our computational methods measure what we intend them to measure?" Method development and construct validation proceed together; computational measures of complex constructs are imperfect estimates, with error, uncertainty and justified interpretation as continuing concerns. Do not promise perfect recovery of a true construct or treat predictive performance alone as proof of validity. The interpretability rationale is general rather than led by a single study.

Language/culture copy centres meaning and theory-guided inference, including checking how operationalisations map to theoretical distinctions. Haslam's horizontal concept creep refers to extension to new kinds of phenomena or contexts (10.1080/1047840X.2016.1082418). Retention of a dominant sense is a separate empirical question alongside contextual broadening, not a necessary part of that definition; distinguish dominant sense stability from proof that a prototype or all aspects of meaning are unchanged. The schizophrenia sense-tracking paper remains linked on the detail page.

Naomi identified gender stereotype content as unfinished work. It remains a broader interest and guiding question on the Cognition detail page, rather than a completed study or an overview example. Existing stigma/dehumanization/common-good contributions remain distinguished from that interest. Measurement framing is consistent with the distinction between constructs and operationalisations discussed in Jacobs & Wallach, Measurement and Fairness (https://arxiv.org/abs/1912.05511).

The overview uses Naomi's revised copy on tandem method development and construct validation, fuzzy constructs, imperfect estimates and interpretability. Its data callout is titled "Studying society and culture through language" and frames human language as a window into cultural and societal change, with written-text examples and linked scale examples. This describes a research approach, not direct evidence of changes in people's beliefs. The overview expands SenseRel as "Types and Dimensions of Word Sense Relations" and uses "Mental Health Stigma Types Benchmark" as the descriptive resource label; canonical publication titles remain unchanged. The stigma summary says the findings support treating stigma as distinct from negative sentiment and toxicity: Section 5.3 of the AACL paper (https://aclanthology.org/2026.aacl-long.120/) reports no reliable association between gold stigma labels and the tested neighbouring classifiers' outputs. Do not recast these proxy-classifier tests as definitive proof of construct separation.

The homepage separates `research_fields` (NLP, computational social science, computational linguistics and social psychology) from substantive `interests` (lexical semantic change, diachronic framing, language/cultural change and mental health/stigma). `profile-academic-details.html` renders the two lists together and Education below; education `research_fields` are shown separately from the awarded qualification, with institution and year on their own line. The scoped layout stacks the lists when the text column is narrow and stacks the portrait above the biography below 1024px, keeping the biography readable on medium screens. Compare the local `blox/resume-biography-3.html` override with upstream blox-tailwind v0.3.1 during theme upgrades.
