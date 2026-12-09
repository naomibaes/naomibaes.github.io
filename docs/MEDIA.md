# Media maintenance

The Media page separates co-authored public-facing articles from independent research coverage. Add items to data/media.yaml, keeping the original outlet and author attribution. Republishing or syndication does not turn an authored article into independent coverage. Do not infer personal interview participation from a coauthor’s quotations.

Use paper to reference an existing canonical publication bundle; related-media renders backlinks on those paper pages. Use paper_url and paper_title for a verified publisher record when a local publication record does not yet exist. Use original article URLs, not search results, for individual items. Profiles/search pages belong under Elsewhere, not as coverage entries. Dates may be omitted when unverified. Keep public copy free of audit notes and avoid reproducing third-party article text/images.

## Initial evidence and outstanding metadata

- Pursuit article: primary page verifies the byline, 5 July 2023 date and related corpus study.
- Common good and mental distress: existing website records identify The Conversation articles and related papers; accessible institutional/syndicated versions corroborate authorship. Month labels avoid date/timezone discrepancies between republications.
- Academy of Science coverage: ConnectSci’s Cosmos archive verifies Petra Stock, 5 November 2023, Haslam/Baes authorship of the study and quotations attributed to Nick Haslam.
- Policy advice coverage: Naomi supplied the current archive URL; her public PhD confirmation slides also list this article as coverage of the Scientometrics study. The archive currently blocks automated access. Do not invent a date, byline or summary until verified.
- The Scientometrics study is currently listed in Updates but has no canonical publication bundle. Media links directly to the verified DOI; add a full publication record in a separately reviewed bibliographic update.
- Muck Rack is a discovery/profile link, not evidence that every listed item is independent press coverage. The canonical 2026 identity/person-first-language article URL was subsequently supplied by Naomi and added as an authored article (see below).

Validation: build and run the standard website checks after changes; check both media-to-paper links and publication-to-media backlinks. Preview at mobile and desktop widths and in both themes.

## Images and grouped coverage

The initial figures and common-good concept illustration were replaced by Naomi’s supplied article photos (see below). The science-of-science thumbnail remains an original local SVG concept illustration, not a data visualization or publisher artwork. Keep descriptive alternative text in data/media.yaml. Do not copy article photographs without verified reuse permission.

Use feature_title on a lead coverage entry and display_with on companion entries to render one feature while retaining each article’s own title, URL, date and byline. Both Cosmos stories share the Science of science feature and publisher paper link. Images stack above the copy on mobile and sit beside it on desktop; figures use contain rather than cropping research content.

## Owner-supplied article photos and additional articles

Naomi supplied five photos and explicitly selected the mapping: depression lettering for anxiety/depression; overhead crowd for common good; person with head on hand for mental distress; seated discussion for the autistic-person article; ADHD newspaper for the shifting-attitudes article. Originals are preserved. Photo credits available in article/institutional sources are displayed; the supplied discussion photo has no verified photographer credit, so none is invented. These replace the previous figures/common-good illustration only on Media.

Both September 2026 articles discuss the identity-first/person-first study, not the ADHD paper, despite the newspaper photo. Pursuit verifies 17 September 2026, its four-author byline and the study link. Naomi supplied the canonical Conversation URL; its 16 September 2026 date and co-authorship are corroborated by the syndicated version previously found. The primary site blocks automated reading; no unverified byline order is asserted. Both articles link to the existing identity/person-first paper, which links back to both.

Photo source hashes (for unchanged supplied inputs):
- anxiety-depression.png: c46bb5aefd9b374381cf125f443d6c032f4d89bf464ceee6a1339d573afaa9d1
- common-good.png: 952746bb3b1379808cecee9fa3902def89f18d8514c45dcf34f2c0281303737f
- mental-distress.png: 13537616a026e3490ebb463754d2c880750e272121d3a10e3e91adad289889cf
- autistic-person.png: 3a66721e31960f0fa473226f3e2cef91480b472bca62aaa5b3ea2d316fc33543
- shifting-attitudes.png: eedea534e120f7311f7cc60099e41e8afcb084602a7f7455e0b035f3454a133a

Supplied photos preserve their full aspect ratio, including the wide discussion photo, so people at the edges are not cropped out. Hugo generates lightweight WebP thumbnails without altering the supplied PNG sources.

Naomi subsequently supplied the Robert Bell photograph of the Australian Academy of Science building for the Science of science feature. It replaces the concept illustration; preserve the embedded credit and full frame. Source SHA-256: a8bf1ee0b02776a600a7749d65a3501cdd45d1443b77a467ec40d4a82ed62bb5.

Naomi supplied revised subtitles for all five authored articles; retain her wording with spelling/punctuation corrections. She requested no separate credit captions for the article photos: show_image_credit: false hides these captions while retaining credit metadata. The Robert Bell building credit remains displayed and embedded in its unchanged source image.

The Scientific eminence study now has a publisher-verified local publication record; both Cosmos entries link to it and it renders media backlinks.
