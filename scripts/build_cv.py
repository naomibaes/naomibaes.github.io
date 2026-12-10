#!/usr/bin/env python3
"""Build a reviewable CV from a private profile JSON and curated public records.

The profile is intentionally kept outside the public repository. The command
never updates the served CV unless --output explicitly names that destination.
"""
import argparse
from html import escape
import json
from pathlib import Path
import reportlab
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether, HRFlowable
import yaml

ROOT = Path(__file__).resolve().parents[1]
ACCENT = colors.HexColor('#075759')
TEXT = colors.HexColor('#172027')
MUTED = colors.HexColor('#45535d')


def clean(value):
    value = str(value).replace('\u2013', '-').replace('\u2014', '-').replace('\u2011', '-')
    return value.replace('\u2018', "'").replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')


def esc(value):
    return escape(clean(value), quote=True)


def linked(label, url):
    return '<link href="{}" color="#075759">{}</link>'.format(esc(url), esc(label))


def frontmatter(path):
    return yaml.safe_load(path.read_text(encoding='utf-8-sig').split('---', 2)[1]) or {}


def setup_fonts():
    font_dir = Path(reportlab.__file__).parent / 'fonts'
    for name, file in [('CV', 'Vera.ttf'), ('CV-Bold', 'VeraBd.ttf'),
                       ('CV-Italic', 'VeraIt.ttf'), ('CV-BoldItalic', 'VeraBI.ttf')]:
        pdfmetrics.registerFont(TTFont(name, str(font_dir / file)))
    pdfmetrics.registerFontFamily('CV', normal='CV', bold='CV-Bold', italic='CV-Italic', boldItalic='CV-BoldItalic')


def build(profile, output, root):
    setup_fonts()
    name = profile['name']
    body = ParagraphStyle('CVBody', fontName='CV', fontSize=9.5, leading=12.8,
                          textColor=TEXT, spaceAfter=4.5, allowWidows=0, allowOrphans=0)
    title = ParagraphStyle('CVTitle', parent=body, fontName='CV-Bold', fontSize=21,
                           leading=25, alignment=TA_CENTER, spaceAfter=5)
    center = ParagraphStyle('CVCenter', parent=body, alignment=TA_CENTER, fontSize=9.5, leading=13)
    small = ParagraphStyle('CVSmall', parent=body, fontSize=8.5, leading=11.4, textColor=MUTED)
    heading = ParagraphStyle('CVHeading', parent=body, fontName='CV-Bold', fontSize=12.7,
                             leading=16, textColor=ACCENT, spaceBefore=11, spaceAfter=3, keepWithNext=True)
    sub = ParagraphStyle('CVSubheading', parent=body, fontName='CV-Bold', fontSize=10.1,
                         leading=13.3, textColor=ACCENT, spaceBefore=6, spaceAfter=4, keepWithNext=True)
    reference = ParagraphStyle('CVReference', parent=body, fontSize=9.1, leading=12.4,
                               leftIndent=10, firstLineIndent=-10, spaceAfter=7)
    bullet = ParagraphStyle('CVBullet', parent=body, leftIndent=10, firstLineIndent=-8,
                            spaceAfter=4)
    story = []
    p = lambda text, style=body: Paragraph(text, style)

    def section(text):
        story.append(p(esc(text), heading))
        story.append(HRFlowable(width='100%', thickness=.5, color=ACCENT, spaceAfter=5))

    def bullets(items):
        for item in items:
            if isinstance(item, dict):
                text = esc(item['text'])
                if item.get('url'): text += ' ' + linked('Details', item['url'])
            else: text = esc(item)
            story.append(p('- ' + text, bullet))

    story.extend([p(esc(name), title), p(esc(profile['role']), center),
                  p(esc(profile['lab']), center), p(esc(profile['institution']), center)])
    contacts = [linked(label, url) for label, url in profile['links'].items()]
    story.append(p(' | '.join(contacts), center))
    story.append(p('Public academic CV. Updated ' + esc(profile['updated']) + '.',
                   ParagraphStyle('CVUpdated', parent=small, alignment=TA_CENTER, spaceAfter=9)))
    section('Research Profile')
    for text in profile['profile']: story.append(p(esc(text)))
    section('Current Appointment')
    story.append(p('<b>' + esc(profile['role']) + '</b> - ' + esc(profile['institution'])))
    story.append(p(esc(profile['lab']) + '. ' + esc(profile['appointment_period']) + '.', small))
    section('Education')
    for row in profile['education']:
        group = [p('<b>' + esc(row['title']) + '</b>'),
                 p(esc(row['institution']) + ' | ' + esc(row['period']), small)]
        group.extend(p(esc(text), small) for text in row.get('details', []))
        if row.get('url'): group.append(p(linked('Thesis', row['url']), small))
        story.append(KeepTogether(group)); story.append(Spacer(1, 3))
    section('Technical Skills')
    for key, value in profile['skills'].items(): story.append(p('<b>' + esc(key) + ':</b> ' + esc(value)))
    section('Selected Publications')
    story.append(p('Full publication record: ' + linked('Google Scholar', profile['links']['Google Scholar']) +
                   '. <b>* Shared first authorship.</b> Consortium author lists are abbreviated; linked records contain full lists.', small))
    streams = yaml.safe_load((root / 'data/research_streams.yaml').read_text(encoding='utf-8'))
    records = []
    for path in (root / 'content/publication').glob('*/index.md'):
        data = frontmatter(path)
        if data.get('redirect_to') or data.get('layout') == 'legacy-redirect': continue
        data['slug'] = path.parent.name.lower().replace(' ', '-')
        records.append(data)
    publication_titles = []
    for stream in streams:
        group = [d for d in records if d.get('research_stream') == stream['id']]
        if not group: continue
        story.append(p(esc(stream['title']), sub))
        for d in sorted(group, key=lambda x: str(x.get('publication_date') or x['date']), reverse=True):
            names = []
            for i, author in enumerate(d['authors']):
                author = name if author == 'admin' else author
                mark = '*' if i < len(d.get('author_notes') or []) and d['author_notes'][i].lower() == 'equal contribution' else ''
                text = esc(author) + mark
                if author == name: text = '<b>' + text + '</b>'
                names.append(text)
            if len(names) > 12:
                names = names[:3] + ['et al. (including <b>' + esc(name) + '</b>)']
            year = str(d.get('publication_date') or d['date'])[:4]
            url = 'https://naomibaes.github.io/publication/' + d['slug'] + '/'
            venue = str(d.get('publication_short') or d['publication'])
            text = ', '.join(names) + ' (' + year + '). ' + linked(d['title'], url) + '. <i>' + esc(venue) + '.</i>'
            if d.get('contribution'): text += ' ' + esc(d['contribution'])
            story.append(p(text, reference)); publication_titles.append(d['title'])
    section('Edited Proceedings')
    for path in (root / 'content/editorial').glob('*/index.md'):
        d = frontmatter(path)
        text = ', '.join(('<b>' + esc(e) + '</b>') if e == name else esc(e) for e in d['editors'])
        text += ' (eds., ' + str(d['date'])[:4] + '). ' + linked(d['title'], d['publication_source']) + '. ' + esc(d['contribution'])
        story.append(p(text, reference))
    section('Selected Research Experience')
    for row in profile['experience']:
        story.append(KeepTogether([p(esc(row['title']), sub),
                                    p(esc(row['institution']) + ' | ' + esc(row['period']), small),
                                    p(esc(row['detail']), small), p('- ' + esc(row['bullets'][0]), bullet)]))
        bullets(row['bullets'][1:])
    story.append(p('Additional Research Roles', sub)); story.append(p(esc(profile['earlier_roles'])))
    section('Teaching, Training and Student Support'); bullets(profile['teaching'])
    section('Selected Awards, Grants and Team Funding'); bullets(profile['funding'])
    section('Selected Research Support'); bullets(profile['support'])
    section('Leadership and Academic Service'); bullets(profile['service'])
    section('Selected Talks and Presentations'); bullets(profile['presentations'])
    story.append(p('Event details and materials: ' + linked('Talks and presentations', 'https://naomibaes.github.io/talks/'), small))
    section('Public Engagement and Media')
    media = yaml.safe_load((root / 'data/media.yaml').read_text(encoding='utf-8'))
    for d in media:
        if d['group'] != 'articles': continue
        byline = d.get('authors', '')
        text = linked(d['title'], d['url']) + '. ' + esc(d['outlet']) + ', ' + esc(d['date_label']) + '. ' + esc(byline) + '.'
        story.append(p(text, reference))
    story.append(p('Selected coverage and article links: ' + linked('Media', 'https://naomibaes.github.io/media/'), small))

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setFont('CV', 8)
        canvas.setFillColor(MUTED)
        canvas.drawString(doc.leftMargin, 25, name + ' | Academic CV | ' + profile['updated'])
        canvas.drawRightString(A4[0] - doc.rightMargin, 25, str(doc.page))
        if doc.page > 1:
            canvas.setStrokeColor(colors.HexColor('#d2dcdd'))
            canvas.line(doc.leftMargin, A4[1] - 25, A4[0] - doc.rightMargin, A4[1] - 25)
        canvas.restoreState()
    output.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(output), pagesize=A4, rightMargin=43, leftMargin=43,
                            topMargin=38, bottomMargin=43, title=name + ' - Academic CV',
                            author=name, subject='Academic CV; updated ' + profile['updated'])
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return publication_titles


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', required=True, type=Path, help='Private profile JSON; do not commit personal intake sources.')
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--site-root', type=Path, default=ROOT)
    args = parser.parse_args()
    profile = json.loads(args.profile.read_text(encoding='utf-8'))
    titles = build(profile, args.output, args.site_root)
    print(json.dumps({'output': str(args.output.resolve()), 'selected_publications': len(titles)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
