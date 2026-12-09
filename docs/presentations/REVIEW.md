# Presentation consolidation review — 9 December 2026

## Scope

Isolated branch `codex/presentation-consolidation`, based on `origin/main` b982231. The separate `streamline-homepage` checkout remains unchanged. Existing talk URLs, originals and deployment configuration are preserved.

- Audited all 15 profile decks and each individual SlideShare page; preserved original descriptions, keywords, upload dates and availability flags in `slideshare-metadata.json`.
- 16 canonical event records: 12 existing, four newly documented (PhD confirmation and completion, Orygen, IC2S2 2026). Confirmation date is 25 February 2024, explicitly supplied by Naomi in this chat.
- 12 original PDFs, 11 unique files; all original SHA-256 values unchanged. PDFs range from 0.96 to 3.79 MiB. No compression required. Duplicate Utrecht original is not copied twice.
- Eleven canonical `slides.pdf` assets. Publications, projects and research/resource pages reuse these through canonical talk URLs and generated related lists.
- Presenters are separate from research authors. ICWSM lists Jemima Kang as presenter; completion seminar lists Nick Haslam and Ekaterina Vylomova as supervisors.
- Four remaining slide exports: ACL 2024, SASP 2023, LChange/EMNLP 2023, PhD confirmation. Five distinct poster exports, if available: ACL 2024/2025, IC2S2 2025, ICWSM 2026, LChange 2026. Working dissemination links remain.

## Public availability

The supplied internal seminars and completion seminar are already publicly viewable on the individually retrieved SlideShare pages. Page counts and title slides match, with full-page transcript comparisons documented in PRESENTATIONS.md. No previously private deck was identified for withholding. Future unverified/private files must remain entirely outside Git, including draft branches, until Naomi approves release.

## Validation

- Nine unit tests pass, including provenance/hash, duplicate-PDF/event and unapproved-draft-PDF guards.
- Hugo extended 0.136.5 production build succeeds: 189 pages, six paginator pages; no generated output committed.
- Pagefind 1.3.0 succeeds: 122 indexed pages. Its existing full-body indexing warning remains; search configuration was not changed.
- Presentation inventory/canonical PDF checks pass. Linux CI exposed platform-dependent path sorting; inventory ordering is now explicitly case-insensitive, with a cross-platform regression test. All 16 event routes exist; all eleven built PDFs match source hashes and return HTTP 200 with application/pdf under desktop and mobile user agents.
- Site validator: zero duplicate publication groups, zero new issues. Two existing DOI-verification baseline entries remain unchanged.
- Audited 21 baseline/profile presentation/poster links: 20 return HTTP 200; obsolete ICWSM upload returns 410 and has been replaced with a verified public re-upload. Full-site external checks: no HTTP 404/410; 12 blocked/uncertain publisher, institutional and profile links remain for manual review (the initial pass had eight; four University of Melbourne endpoints returned 403 on the final pass).
- Visual review in the local browser at normal desktop width and 390 × 844: ICWSM, completion seminar and publication cross-links render without horizontal overflow (375px content viewport at 390px window width). Jemima’s role and completion supervisors were verified in rendered content. Light/dark appearance and keyboard traversal were checked, and local search returned 71 SIBling results including presentation pages. The in-app browser did not apply zoom shortcuts, so actual 200% browser zoom remains unverified. No full accessibility audit is claimed.
- A loopback-only local preview is running; its machine-specific address is supplied privately in chat. Serve `.maintenance-build` locally to restart it. Other chats’ preview processes were left alone.

## Sources and remaining limitations

See `inventory.csv`, `link-audit.csv`, source metadata in each talk and `slideshare-metadata.json` for per-event evidence and uncertainties. Host/programme cross-checks include [Utrecht](https://nlp.sites.uu.nl/2025/09/11/nltp-content-meetings-september-16-dimensions-of-semantic-change-applying-the-sibling-framework-to-mental-health-concepts-by-naomi-baes/), [ICWSM](https://www.icwsm.org/2026/program.html), [LChange](https://www.changeiskey.org/event/2026-eacl-lchange/) and [IC2S2](https://ic2s2-2026.org/program/).

Clock times not independently established are recorded as date-only rather than reusing incorrect offsets. NRC’s description title differs from its deck title; the deck title is retained. The official LChange “poster” URL is the same 13-slide deck, so it is hosted once as slides. The original source descriptions and remaining missing facts are preserved rather than filled in speculatively.

No merges, deployment workflows or public preview hosting were invoked. This draft is for Naomi’s review.

## SfS addition

Naomi approved public release of the complete 21-slide SfS flash talk and supplied title image in this chat on 9 December 2026. Added the 30 November 2026 workshop record with separate presenter attribution and related publications/resources; under-review work remains described as under review. Current inventory: 17 event records and 12 distinct hosted slide decks. No SlideShare upload or public workshop programme was found; dates/title/host come from the supplied title slide.

## Resource and preview revision

Added the psychology corpus and LSC-Eval evaluation framework to canonical research resource references, inherited by related talks. Cards now show event information rather than abstracts, and SlideShare links are absent from all 17 talk detail pages while source URLs remain archived. Full abstracts and local PDF links remain available on detail pages. Hugo build and source/rendered-link validation pass with no new issues.

Final resource/preview checks: all 17 full talk abstracts match the previous revision exactly; rendered talk and publication pages contain no SlideShare links. The external pass has no HTTP 404/410 and 15 blocked/uncertain endpoints, up from 12 on the previous pass. Both supplied GitHub resource repositories were verified reachable. Desktop and 390px mobile event cards were checked in light/dark mode with no horizontal overflow.

## Venue, image and profile corrections

Country labels are now included in in-person talk locations. Naomi confirmed Orygen Centre, Melbourne, Australia and its first industry-relevant research talk context, and remote participation in LChange’26 (host event: Rabat, Morocco). Peppers Noosa Resort & Villas is in Noosa Heads, QLD, Australia. Added the supplied PhD confirmation photo and the original AACL stigma poster as a publication resource, with Jemima Kang and Alsa Wu credited for presentation preparation. Corrected the two garbled Tübingen spellings in the current profile. No talk-topic grouping or publication positioning changes have been made.
