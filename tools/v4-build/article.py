"""Long-form article layout for the calm guide and comparison pages (2026-10-07):
page hero -> two-column body (sticky contents list that tracks the section being read, article column)
-> FAQ -> CTA, plus a reading-progress line. Styles .ar-*, script "Articles" in js/upcore-v5.js.
2026-12-04: one read-time calculation (read_minutes) for the article pages and the /insights hub, and the
shared byline/date line (byline) for library pages built in Python."""
import re
import chrome as C
import calm as K

WPM = 230          # reading speed behind every "N min read" on the site
MIN_MINUTES = 3    # shortest read time shown
MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
_ARTICLE_RE = re.compile(r'<article class="ar-body" data-article>(.*?)</article>', re.S)


def words(html):
    return len(re.sub(r'<[^>]+>', ' ', html).split())


def read_minutes(html):
    """THE read-time calculation, used by page() below and by build_insights.py: words in the article body
    (section text; the h2 section titles don't count) / WPM, rounded, at least MIN_MINUTES."""
    body = re.sub(r'<h2[\s>].*?</h2>', ' ', html, flags=re.S)
    return max(MIN_MINUTES, round(words(body) / WPM))


def page_minutes(page_html):
    """Read time of a built article page, from its article column, so the /insights hub shows the same number
    as the page itself. None when the page has no article column."""
    m = _ARTICLE_RE.search(page_html)
    return read_minutes(m.group(1)) if m else None


def human_date(iso):
    """'2026-03-06' -> 'Mar 6, 2026'; '' stays ''."""
    if not iso:
        return ''
    y, m, d = (int(x) for x in iso.split('-'))
    return f'{MONTHS[m - 1]} {d}, {y}'


def byline(author='', published='', updated=''):
    """The hero meta line of a library page: byline (linked to the author's section on /about), Published and,
    when later, Updated. Same output as build_library.py's line for JSON articles."""
    import authors as AU
    return ''.join([f'<span>By {AU.link(author)}</span>' if author else '',
                    f'<span>Published {human_date(published)}</span>' if published else '',
                    f'<span>Updated {human_date(updated)}</span>' if updated and updated > (published or '') else ''])


def page(trail, eyebrow, h1, lead, sections, meta_line='', aside='', extra='', show_time=True):
    """sections: [(id, h2, html)]; an empty h2 renders an untitled intro. Returns (hero_html, body_html, minutes)."""
    toc = ''.join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", h)}</a></li>' for i, h, _ in sections if h)
    secs = ''.join((f'<section class="ar-sec" id="{i}" aria-labelledby="{i}-h"><h2 id="{i}-h" class="ar-h2">{h}</h2>{b}</section>' if h
                    else f'<section class="ar-sec ar-intro" id="{i}" aria-label="Introduction">{b}</section>') for i, h, b in sections)
    mins = read_minutes(secs)
    meta = f'<p class="ar-meta" data-reveal style="--d:4">{f"<span>{mins} min read</span>" if show_time else ""}{meta_line}</p>'
    hero = K.hero_page(trail, eyebrow, h1, lead, extra=extra + meta, cls='h-hero--article')
    body = f'''<div class="ar-progress" aria-hidden="true"><i></i></div>
<section class="h-sec ar-wrap" aria-label="Article"><div class="wrap ar-grid">
<aside class="ar-side"><nav class="ar-toc" aria-label="On this page" data-toc><p class="h-col">On this page</p><ol>{toc}</ol></nav>{aside}</aside>
<article class="ar-body" data-article>{secs}</article>
</div></section>'''
    return hero, body, mins


def callout(label, html):
    return f'<div class="ar-call"><p class="ar-call-k">{label}</p>{html}</div>'


def table(cols, rows, label, us=None):
    """cols: header labels (first is the row-header column); rows: [(key, v1, v2, ...)]; us: index of the highlighted column (1-based)."""
    head = '<div class="cmp-row cmp-head" role="row"><div role="columnheader"><span class="sr">' + cols[0] + '</span></div>' + ''.join(
        f'<div class="cmp-c{" is-us" if us == j else ""}" role="columnheader">{c}</div>' for j, c in enumerate(cols[1:], 1)) + '</div>'
    body = ''.join(f'<div class="cmp-row" role="row"><div class="cmp-k" role="rowheader">{r[0]}</div>'
                   + ''.join(f'<div class="cmp-c{" is-us" if us == j else ""}" role="cell"><span class="cmp-l">{cols[j]}</span>{v}</div>' for j, v in enumerate(r[1:], 1)) + '</div>'
                   for r in rows)
    n = len(cols) - 1
    return f'<div class="cmp ar-cmp ar-cmp--{n}" role="table" aria-label="{label}">{head}{body}</div>'


def ld_article(key, headline, desc, mins, faq=None, published='2026-10-07', modified=None, author=None, reviewer=None):
    """author/reviewer: authors.py slugs (None credits the Organization). dateModified falls back to the
    publish date, so it can never be earlier than datePublished."""
    import authors as AU
    published = published or '2026-10-07'
    node = {'@type': 'Article', 'headline': headline, 'description': desc, 'url': C.SITE + C.FINAL_URL[key],
            'datePublished': published, 'dateModified': max(modified or published, published), 'inLanguage': 'en',
            'author': AU.person(author) if author else {'@id': C.ORG_ID}, 'publisher': {'@id': C.ORG_ID}, 'timeRequired': f'PT{mins}M',
            'image': C.OG_IMAGE, 'mainEntityOfPage': C.SITE + C.FINAL_URL[key]}
    if reviewer:
        node['editor'] = AU.person(reviewer)
    return [node] + ([K.faq_ld(faq)] if faq else [])
