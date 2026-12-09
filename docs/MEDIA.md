# Media maintenance

The Media page separates co-authored public-facing articles from independent research coverage. Add items to data/media.yaml, keeping the original outlet and author attribution. Republishing or syndication does not turn an authored article into independent coverage. Do not infer personal interview participation from a coauthor’s quotations.

Use paper to reference an existing canonical publication bundle; related-media renders backlinks on those paper pages. Use paper_url and paper_title for a verified publisher record when a local publication record does not yet exist. Use original article URLs, not search results, for individual items. Profiles/search pages belong under Elsewhere, not as coverage entries. Dates may be omitted when unverified. Keep public copy free of audit notes and avoid reproducing third-party article text/images.

## Initial evidence and outstanding metadata

- Pursuit article: primary page verifies the byline, 5 July 2023 date and related corpus study.
- Common good and mental distress: existing website records identify The Conversation articles and related papers; accessible institutional/syndicated versions corroborate authorship. Month labels avoid date/timezone discrepancies between republications.
- Academy of Science coverage: ConnectSci’s Cosmos archive verifies Petra Stock, 5 November 2023, Haslam/Baes authorship of the study and quotations attributed to Nick Haslam.
- Policy advice coverage: Naomi supplied the current archive URL; her public PhD confirmation slides also list this article as coverage of the Scientometrics study. The archive currently blocks automated access. Do not invent a date, byline or summary until verified.
- The Scientometrics study is currently listed in Updates but has no canonical publication bundle. Media links directly to the verified DOI; add a full publication record in a separately reviewed bibliographic update.
- Muck Rack is a discovery/profile link, not evidence that every listed item is independent press coverage. The 2026 identity/person-first-language article still needs its canonical article URL verified before adding it; it is not silently treated as a coverage item.

Validation: build and run the standard website checks after changes; check both media-to-paper links and publication-to-media backlinks. Preview at mobile and desktop widths and in both themes.

## Images and grouped coverage

Existing publication figures are reused as thumbnails for the mental-distress and anxiety/depression articles through Hugo page resources, with no duplicate source assets. The common-good and science-of-science thumbnails are original, local SVG concept illustrations, not data visualizations or publisher artwork. Keep descriptive alternative text in data/media.yaml. Do not copy article photographs without verified reuse permission.

Use feature_title on a lead coverage entry and display_with on companion entries to render one feature while retaining each article’s own title, URL, date and byline. Both Cosmos stories share the Science of science feature and publisher paper link. Images stack above the copy on mobile and sit beside it on desktop; figures use contain rather than cropping research content.
