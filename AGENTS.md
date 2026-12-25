# Persistent website maintenance instructions

## Codex commit attribution

When Codex contributes substantive work to a commit in this repository, keep the human author and include the following trailer once, separated from the commit message body by a blank line.

```text
Co-authored-by: Codex <267193182+codex@users.noreply.github.com>
```

Preserve other contributors' credits. Omit the Codex trailer for human-only work, trivial edits, or when Codex only stages, tests, commits, merges or pushes existing work. Apply this to new commits only. Do not rewrite published history to add attribution.

## Scope and academic integrity
- Maintain Naomi Baes's academic website at https://naomibaes.github.io/ using the existing Hugo Blox infrastructure. Read docs/MAINTENANCE.md and docs/AUDIT.md before substantial work.
- Present both methodological contributions to NLP and substantive contributions to computational social science and psychology. Do not inflate impact, authorship, awards, funding, acceptance status, or findings. Use supplied evidence or authoritative publisher/institutional sources; record sources in the PR.
- Existing biography is in content/authors/admin/index.md. Verify time-sensitive affiliation and career claims rather than copying older branches. The streamline-homepage branch is preserved historical work, not the current factual source.
- Naomi requested streams Computational Methods & Evaluation and Language Change & Cultural Change, with Cognition & Communication recommended in the draft over her alternative Social Cognition & Representations. Keep diachronic framing identified as a developing direction. Science of Science is an additional publication group, not a fourth headline stream. Changes remain subject to her PR review.
- Technical maintenance may proceed on a branch; substantive positioning, selection of featured work, and changes to research claims require review and explicit approval.

## Preserve work and compatibility
- Inspect Git status and local commits before editing. Preserve all unrelated changes; never reset, discard, rewrite, or force-push existing work.
- Use a separate codex/ branch/worktree based on current origin/main for each task. Prepare draft PRs with evidence, validation results, limitations, and decisions requested.
- Never merge into main, trigger deployment, or publish without Naomi's explicit approval. Do not run deployment workflows or push main. Existing main pushes trigger Pages deployment.
- Preserve URLs, slugs, academic content, assets, and functionality. If a move is unavoidable, plan redirects and test old URLs first; disableAliases is currently enabled, so aliases must be verified in the generated output.
- Retain Hugo Blox/modules unless a compelling migration case is separately approved. Keep build versions consistent with .github/workflows/publish.yaml (Hugo extended 0.136.5).

## Content conventions
- Publication bundles under content/publication/ are the current curated display source. Verify author order, equal contribution, venue, type, dates, DOI, abstract, and resource links from the primary record. Use admin for Naomi in new records; do not silently rewrite existing coauthor identities.
- DOI is a bare identifier (10.xxxx/...), not a fabricated value. If unavailable, explain this in the PR and narrowly review any validation exception. Keep preprint and published versions on one existing canonical page unless there is a justified distinction.
- Never bulk-run the BibTeX importer over curated content without reviewing a diff. publications.bib and per-bundle citations can drift; reconcile against canonical publication records, preserving existing bundle URLs.
- Reuse canonical publication/project/talk pages from short updates. Avoid duplicating abstracts, biographies, and award histories across pages. Follow docs/MAINTENANCE.md for all six content types.
- Use meaningful link labels, descriptive alt text, valid heading hierarchy, accessible contrast, keyboard focus, and layouts that fit narrow screens in both themes.

## Validation and review
- Install scripts/requirements.txt; run python -m unittest discover -s scripts/tests.
- Build into .maintenance-build using the documented environment overrides, never tracked public/ or resources/ caches. Run python scripts/validate_site.py. Run --external for link-related PRs or recurring audits.
- New internal broken links, missing fragments, metadata problems, and duplicate normalized titles/DOIs fail validation. scripts/validation-baseline.json is an explicit legacy-debt list, not permission to add defects. Remove resolved entries. Never regenerate it to make a failing PR green; additions need explanation and review.
- External 404/410 fail the optional external audit; 403, 429, network failures, and server errors require manual investigation. Never delete academic links solely because a bot request was blocked.
- Visually review representative pages at 390px and desktop widths; test navigation, search, keyboard access, light/dark mode, and 200% zoom when changing UI. Do not claim a full accessibility audit from automated tests.
- Do not commit generated output, reports, caches, credentials, or personal intake notes. Inspect staged diff and Git status before committing.
- Report what changed, test results, existing debt, and any unverified claims. Keep PRs scoped; no automatic main merges or deployments.

## Presentations and posters
- Follow docs/PRESENTATIONS.md. Use the external intake folder configured in local Git presentations.intake (or PRESENTATION_INTAKE); its exact path is kept in chat/local configuration. Preserve all originals and filenames; inspect title slides and metadata, match public records, deduplicate by SHA-256, and copy only verified-public or explicitly approved PDFs to the canonical talk bundle. Previously private/internal decks require Naomi’s approval before any public-repository copy, even on a draft branch. A draft Hugo page does not keep its PDF private.
- Keep one event record in content/talks/<existing-bundle>/index.md and one slides.pdf/poster.pdf per actual asset. Distinguish presenters, research authors and supervisors; date is the actual event date, never the upload date. Preserve old URLs and supplementary SlideShare links.
- Use related_publications/related_resources and the presentation shortcodes for cross-links. Regenerate docs/presentations/inventory.csv using scripts/presentation_inventory.py and run --check before committing. scripts/presentation_intake.py scans intake without modifying it. Record source URLs, dates, public availability/approval, hashes and unresolved facts. Do not copy private notes or download tokens into the metadata archive.

- Talk previews show event/location/date rather than research abstracts. Keep full abstracts on detail pages. Do not render SlideShare links on talk or related publication detail pages; preserve them only in provenance/inventory.
- Link the psychology corpus only where relevant; the diachronic WSD paper does not use it. Publications using SIBling/LSC-Eval link the corpus where appropriate; LSC-Eval also links resources/LSC-Eval (LSCD_method_evaluation) alongside the synthetic-LSC pipeline. Talks inherit shared resources from related publications via functions/presentation_resources.html.

- Talk location labels include countries. Online/remote talks identify the host country separately and do not imply physical attendance.

- Public attachment labels are Paper, Slides and Poster, without file-format suffixes. Do not render Cite buttons.

- Media entries follow docs/MEDIA.md and data/media.yaml. Distinguish co-authored articles, independent research coverage and syndication; verify bylines and link canonical related papers.


- Research-figure captions describe the content and link its source study; avoid unverified claims of conceptual ownership or personal contribution disclaimers.
