# Initial website audit — 9 December 2026

## Scope and evidence

Audited maintenance branch based on origin/main 399bdda: source/configuration/workflows, production-style Hugo output, publication metadata and generated links. Live homepage desktop review and research-page review at a 390 x 844 viewport were read-only. This is a prioritized initial audit, not a full WCAG certification, citation verification, or search-engine indexing report. No academic content, categories, URLs, deployment configuration or hosting has been changed in this infrastructure PR.

The site already conveys a strong interdisciplinary connection between NLP methods and psychological questions. SIBling, LSC-Eval, SenseRel and mental-health applications are visible. The opportunity is to make the relationship between methods, substantive questions and reusable outputs easier to scan and maintain, with evidence behind every contribution claim.

## Findings and proposed work

Effort: S = a focused change; M = several pages or a validation pass; L = a separate design/content project. Priorities reflect reader impact and maintenance risk, not academic importance. Each row is a proposed separate PR unless marked implemented.

| Priority / effort | Evidence and consequence | Proposed acceptance criteria | Decision type |
| --- | --- | --- | --- |
| P0 / S | content/research/methods-tools/_index.md starts with `* block: markdown`, lacks YAML front matter, and exposes unstructured block configuration as content. The build succeeds despite the source error. | Convert to valid Hugo page/landing structure while preserving /research/methods-tools/ and all academic text; verify rendered page and internal links. | Technical repair; wording changes separately reviewed |
| P0 / S | content/news/conferences/index.md links twice to absent /publication/preprint_2025/. Generated-link audit records one distinct missing destination from that page. | Point references to the verified existing LSC-Eval page; assess whether the old preprint URL had public use and needs a tested redirect. | Technical link repair after identity confirmation |
| P1 / S | Live /research/ at 390px has document scroll width 555px. Source uses repeat(3, minmax(220px, 1fr)); white card backgrounds are hard-coded. | Cards stack without horizontal scrolling at 320/390/768px; verify both themes and 200% zoom. Preserve card text and URLs. | Technical design |
| P1 / S | config/_default/hugo.yaml has baseURL https://example.com/; publish.yaml overrides it for deployment, but generic local/non-Pages builds can generate wrong canonical URLs. params.yaml retains starter SEO description and GetResearchDev account. | Use actual site URL consistently; approve a concise factual interdisciplinary description and correct/remove template social account. Inspect canonical, OG, Twitter, sitemap and robots output in the exact production build. | Technical configuration plus review of public description |
| P1 / M | 11 of 15 publication bundles have empty DOI fields, even where paper links or publications.bib contain possible identifiers. 10 have template slides/project associations; 7 unnamed custom links. | Verify primary publisher records; populate only confirmed DOI/type/date/author information, remove irrelevant example associations, label valid custom links. Keep existing bundle paths. | Evidence-based metadata maintenance |
| P1 / M | External GET audit: 252 unique rendered URLs, 242 reachable, two 404/410 and eight uncertain. Details below. | Find authoritative replacements or archived host pages; retain academic context. Manually check blocked links; rerun report. | Technical link maintenance |
| P1 / M | Live research page has only h3 elements for cards; section titles appear visually as headings but are absent from h1/h2 DOM hierarchy. Several profile links expose icon identifiers as accessible names. | Ensure one meaningful page h1, hierarchical h2/h3 sections, descriptive social labels, keyboard-visible focus and functional mobile menu/search. Check alt text, contrast, zoom and screen-reader landmarks on representative pages. | Technical accessibility; theme overrides kept small |
| P1 / M | Profile is now postdoctoral at Tübingen; content/_index.md explicitly withholds the CV button because static/resume.pdf is June 2026. Historical homepage branch still describes a Melbourne PhD role. | Naomi supplies/approves current CV and affiliation timeline; restore CV access only after review. Keep preserved branch as historical backup and selectively port design rather than merging old biography wholesale. | Owner factual approval |
| P2 / M | /research/social-meaning/ still lists stigma and identity/person-first work without links despite existing 2026 publication bundles. Mental-health page links older selected work but omits newer ADHD work. | Cross-link verified existing records and audit summaries for current scope, with approved selection and no new inferred results. | Academic selection/wording approval |
| P2 / M | Homepage and research overview use different stream labels; content repeats across biography, selected contributions, research pages, projects, resources, updates and old news. | Agree a reader journey: research question -> contribution -> evidence/paper -> code/data; retain short teasers and canonical detail pages. Preserve legacy news URLs while using updates as the intake ledger. | Positioning approval plus technical reuse |
| P2 / M | Provisional requested streams are Computational Methods & Evaluation, Language & Cultural Change, Language & Cognition. Existing pages/categories differ. | Prepare a mapping and examples before any replacement. Show where NLP method contributions and psychological/social-science findings appear, with no invented cognition programme. Retain all established URLs. | Explicit owner approval required; not implemented |
| P2 / S–M | Seven top-level nav links; /resources/ is discoverable via research but absent from the main menu. Homepage repeats “See all publications” and “View all publications”. | Review task-oriented nav and one clear publication CTA; test mobile menu, search and code/data discovery with a new visitor. No URL removal. | Technical navigation plus owner preference |
| P2 / M | Publication authors mix admin and literal Naomi Baes; publication type fields may not distinguish workshop/conference proceedings consistently. BibTeX root has only four entries versus 15 publication bundles. | Verify authorship identity links, CSL types and cite.bib equivalence. Establish a reconciled canonical record before enabling reliable import. Inspect generated scholarly citation meta tags and structured data, including date, venue, DOI and accessible full-text URLs. | Metadata review; no automatic bulk rewrite |
| P2 / M | Existing generated artifacts are tracked: 269 public/ files and 165 resources/ files. Local default build uses a different installed Hugo (0.145.0) from deployment (0.136.5). | Use isolated build/cache paths now; later remove tracked generated files only in a dedicated reviewed PR after proving deployment parity. Keep Hugo upgrade separate from maintenance setup. | Technical workflow |
| P2 / S–M | Existing BibTeX workflow imports on main changes and opens a PR; updater-wip runs only for HugoBlox owner and provides no audit for this repository. netlify.toml and Pages have separate build/search commands; Pagefind is unpinned in deployment. | Draft importer PRs (implemented); evaluate duplicate prevention and safe path matching before imports. Identify whether Netlify is still used before changing it. Align build/search versions in a separate tested PR. | Technical workflow with hosting decision |
| P3 / M | No baseline of indexing, performance, accessible interaction quality or search intent. Homepage is text-heavy above the fold; this is a design observation, not a measured ranking deficiency. | With approval, benchmark representative pages for loading, layout shift, crawl/index status and scholarly discovery. Review citation downloads, ORCID/Scholar consistency, image alternatives and paper/code pathways. Measure before optimizing or adding analytics. | Technical measurement; no new tracking without review |

## Broken and uncertain links

Confirmed HTTP outcomes during the initial audit (recheck before changing):

- **404**: https://www.gu.se/en/event/change-is-key-using-llms-in-the-humanities-and-social-sciences — linked from /news/conferences/ and /talks/conceptual_change_2025/.
- **410**: https://www.slideshare.net/slideshow/a-multidimensional-computational-analysis-of-dehumanization-in-incel-discourse-48b4/287807673 — linked from publication listing, ICWSM publication page and /talks/icwsm_2026/.
- **Missing local destination**: /publication/preprint_2025/ — from /news/conferences/.

Manual review is needed for Wiley DOI/abstract links (two requests), the AIIA Outcomes Report PDF, a ScienceDirect article, two Taylor & Francis articles, LinkedIn profile (999) and a LinkedIn share URL (timeout). These are not classified as broken. External fragments, soft 404s and correctness of the linked scholarly record were not verified automatically. The local ignored JSON report contains per-URL source pages, status and redirect destination.

## Metadata and duplication inventory

- 15 publication bundles; no duplicate normalized titles or normalized DOI values detected. This does not exclude similar-title duplicates, preprint/published pairs, or discrepancies in cite.bib.
- 30 baseline issues: 11 DOI verification tasks, 10 example associations, 7 unnamed custom links, 1 missing front matter, and 1 broken internal destination. The machine baseline is authoritative for exact entries; counts must be rechecked after edits.
- The machine baseline in scripts/validation-baseline.json records every existing issue precisely; 29 are metadata/content issues and one is an internal-link issue.
- publications.bib is incomplete (four records) and contains local Zotero file paths. Do not treat it as the authoritative complete CV or bulk import over curated bundles. A dedicated reconciliation should remove machine-local paths from future public exports.
- content/news/conferences/ duplicates chronology also present in updates and individual talks. Keep its URL, but avoid maintaining parallel detailed timelines going forward.
- Research descriptions and canonical publication titles sometimes differ (e.g. topic summaries used as link labels). Descriptive labels are not themselves duplicate records; verify that summaries accurately represent the source paper.

## Infrastructure implemented in this PR

AGENTS.md records preservation, evidence, positioning and approval rules. docs/MAINTENANCE.md defines repeatable intake and review for all six content types, source ownership and commands. The GitHub issue form and draft PR template reduce repeated manual instructions. The importer is set to create draft PRs.

A read-only-permission Actions workflow builds Hugo without deploying, generates pinned Pagefind assets, tests validators, gates metadata/internal-link regressions and duplicate publications, and uploads reports. External audit is manual opt-in because remote hosts can be unreliable. The explicit checked-in legacy baseline keeps the backlog visible without making every PR fail for existing issues; it must not be expanded to hide regressions.

## Next three review batches

1. **Technical reliability:** repair malformed methods page, broken internal/external links and mobile grid. Validate original URLs, both themes and keyboard/search.
2. **Discoverability and consistency:** verify publication metadata/citations, replace template SEO, add clear resource discovery, obtain updated CV and verify identity/affiliation records.
3. **Academic narrative and reuse:** Naomi approves stream mapping and featured contributions; then reduce duplicate prose and assemble methods-to-substantive-findings pathways without losing content.

## Recurring review recommendation

Start with a monthly automated build/link report and a quarterly AI-assisted content/design review, each producing a concise exception report and scoped draft PRs. Keep academic claims, stream changes and publishing under Naomi's approval. docs/MAINTENANCE.md explains the mechanism. No new schedule, auto-merge or deployment has been activated by this work.


## Initial validation results

Hugo extended 0.136.5 production build succeeds (184 pages, plus 5 paginator pages); isolated fresh output passes the regression gate with 30 known issues and zero new issues. Five validator tests pass. External audit deliberately exits nonzero for the two confirmed 404/410 URLs; these remain visible proposals rather than silently suppressed errors. Live mobile research overflow is confirmed at 555px document width in a 390px viewport. Full keyboard, screen-reader, contrast and search interaction reviews remain follow-up work. GitHub CI supplies the Linux build and pinned Pagefind check.
