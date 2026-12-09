# Technical reliability review — 9 December 2026

Preserves all existing research categories, public academic wording and URLs. Repair methods front matter, semantic research headings, responsive cards, theme-neutral backgrounds, focus visibility and profile labels. Add Code & Data navigation; correct canonical base URL and template SEO description/account. Preserve the preprint URL using an explicit redirect because aliases are disabled.

## Metadata evidence

Nine previously blank DOIs completed from exact-title primary records:
- Frontiers Psychology: https://doi.org/10.3389/fpsyg.2022.870549 (Crossref title match).
- PLOS One: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0288027
- Semantic Shifts: https://aclanthology.org/2023.lchange-1.13/
- Trauma: https://doi.org/10.58734/plc-2023-0002 (Crossref title match).
- Common good: https://doi.org/10.1111/bjso.12713 (Crossref title match).
- PLOS Mental Health: https://journals.plos.org/mentalhealth/article?id=10.1371/journal.pmen.0000032
- SIBling: https://aclanthology.org/2024.acl-long.76/
- LSC-Eval: https://aclanthology.org/2025.findings-acl.570/

Removed irrelevant example project/slides associations and labeled unnamed custom resource links. No authorship, abstract, findings, or date changes inferred from identifiers. Two blank DOI fields remain: SenseRel and AACL. Publisher checks must distinguish absent DOIs from failed requests. Crossref search was rate-limited (429); it is not evidence that a DOI is unavailable. AACL publisher record exists at https://aclanthology.org/2026.aacl-long.120/ and does not display a DOI. Existing date fields may represent preprint/online publication rather than final venue dates; date reconciliation remains separate and must not invent day precision.

Existing identifiers for ADHD, ICWSM, identity/person-first language and sense prevalence were retained. No bulk bibliography import or author-identity rewrite performed.

## Link handling

The missing preprint links now point to the curated LSC-Eval page. The removed Gothenburg event listing is replaced with local talk details and the organizer; original address retained as text. Slideshare reports ICWSM slides gone: retain original address as text and direct readers to the published paper, without claiming the paper is a slide replacement.

## Validation and limitations

Hugo extended 0.136.5 production build succeeds. Five validator tests pass. External audit: no confirmed 404/410 URLs after repairs. Blocked requests remain manual checks. No full WCAG certification claimed. Research mobile overflow was measured before (555px at 390px) and after repair (within viewport). Desktop/mobile visual review performed; final landing layout retained to avoid introducing dated child-page listings. Full screen-reader, 200% zoom and search interaction review remain limitations. All three provisional research-stream labels remain unapplied.

JSP DOI independently verified via https://pubmed.ncbi.nlm.nih.gov/38852168/ and https://www.tandfonline.com/doi/full/10.1080/00224545.2024.2363354. Online-first versus issue publication dates differ; no date was overwritten.
