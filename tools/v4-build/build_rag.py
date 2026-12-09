"""Website assistant (Ari) retrieval index, 2026-12-04.
Reads every built page's <main>, skips decorative and duplicate markup (scripts, styles, svg, aria-hidden,
buttons, the nav), and splits it into sections at h2/h3 and at each FAQ question, about 60 to 220 words each.
Writes api/_lib/rag-index.json for api/chat.js, which ranks the chunks with BM25 per question and gives the
model the best few as its sources. Campaign pages (the quiz LPs, the $3 toolkit, the demo builder) and the
404 and booking pages are left out on purpose. Run by build_all.py after the pages and the sitemap."""
import os, re, json, glob, html
from html.parser import HTMLParser

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = os.path.join(ROOT, 'api', '_lib', 'rag-index.json')
SKIP_PAGES = {'404.html', 'ai-operations.html', 'build-your-demo.html', 'assessment.html', 'lp/governance-index.html',
              'lp/ai-maturity-index.html', 'lp/maturity-review.html', 'sdlc-agent.html'}
SKIP_DIRS = ('demos/', 'preview/', 'tools/', 'node_modules/', 'lp/')
SKIP_TAGS = {'script', 'style', 'svg', 'nav', 'button', 'form', 'noscript', 'template', 'select', 'input', 'textarea'}
BLOCK = {'p', 'li', 'dt', 'dd', 'td', 'th', 'figcaption', 'blockquote', 'summary', 'b', 'h1', 'h2', 'h3', 'h4', 'h5', 'span', 'div', 'small', 'cite', 'em', 'code', 'q', 'a', 'strong', 'i'}
VOID = {'br', 'img', 'hr', 'meta', 'link', 'source', 'wbr', 'col', 'input', 'path', 'circle', 'rect', 'use', 'stop'}
MAX_WORDS, MIN_WORDS = 220, 12
INLINE = {'span', 'b', 'i', 'em', 'strong', 'small', 'a', 'code', 'q', 'cite'}
# Short names shown in Ari's "From" line; other pages use their <title> up to the first colon.
NAMES = {'/': 'Home', '/ai-native-engineering': 'AI-Native Engineering', '/ai-engineering-governance': 'AI Governance',
         '/business-process-automation': 'Business Process Automation', '/fractional-ai-officer': 'Fractional AI Officer',
         '/forward-deployed-engineer': 'Forward Deployed Engineer', '/results': 'Results', '/about': 'About',
         '/security': 'Security & trust', '/contact': 'Contact', '/insights': 'Insights',
         '/who-we-help/tech-software': 'Tech & software teams', '/who-we-help/ecommerce-retail': 'Ecommerce & retail',
         '/who-we-help/operations-heavy': 'Operations-heavy businesses',
         '/who-we-help/professional-services': 'Professional services'}


def clean(t):
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r'\s+([,.;:!?)%’])', r'\1', t)    # no space before punctuation split off by an inline tag
    t = re.sub(r'([(“$])\s+', r'\1', t)
    t = re.sub(r'(?<=\w) -(?=\w)', '-', t)        # <span>AI</span>-native
    return t.strip()


class Page(HTMLParser):
    """Collects (kind, text, anchor) items in reading order: kind is 'h' (heading, with level) or 't' (text)."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.items, self.buf, self.in_main, self.skip, self.anchor = [], [], [], 0, 0, ''

    def flush(self):
        t = clean(''.join(self.buf))
        self.buf = []
        if t and self.in_main and not self.skip:
            self.items.append(('t', t, self.anchor))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in VOID:
            if tag == 'br':
                self.buf.append(' ')
            return
        if tag in INLINE:
            self.buf.append(' ')
        hidden = tag in SKIP_TAGS or a.get('aria-hidden') == 'true' or 'hidden' in a
        self.stack.append((tag, hidden, self.anchor))
        if tag == 'main':
            self.in_main += 1
        if hidden:
            self.skip += 1
        if tag == 'section':
            self.anchor = a.get('id', '')
        if tag in ('h1', 'h2', 'h3', 'h4', 'summary', 'p', 'li', 'dt', 'dd', 'td', 'th', 'figcaption', 'blockquote', 'tr'):
            self.flush()

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if tag in INLINE:
            self.buf.append(' ')
        while self.stack:
            t, hidden, prev = self.stack.pop()
            if t in ('h1', 'h2', 'h3', 'h4', 'summary'):
                txt = clean(''.join(self.buf)); self.buf = []
                if txt and self.in_main and not self.skip:
                    self.items.append(('h' + ('5' if t == 'summary' else t[1]), txt, self.anchor))
            elif t in ('p', 'li', 'dt', 'dd', 'figcaption', 'blockquote', 'tr', 'td', 'th'):
                self.buf.append(' ' if t in ('td', 'th') else '')
                if t not in ('td', 'th'):
                    self.flush()
            if hidden:
                self.skip -= 1
            if t == 'main':
                self.flush(); self.in_main -= 1
            if t == 'section':
                self.flush(); self.anchor = prev
            if t == tag:
                break

    def handle_data(self, d):
        if self.in_main and not self.skip:
            self.buf.append(d)


def url_of(p):
    u = '/' + p[:-5]
    u = re.sub(r'/index$', '', u)
    return u or '/'


def chunks_for(path):
    s = open(os.path.join(ROOT, path), encoding='utf-8', errors='ignore').read()
    if re.search(r'<meta name="robots" content="noindex', s):
        return []
    title = html.unescape(re.search(r'<title>([^<]*)</title>', s).group(1)).split(' | ')[0].strip()
    desc = re.search(r'<meta name="description" content="([^"]*)"', s)
    p = Page(); p.feed(s); p.flush()
    url, out = url_of(path), []
    NAMES.setdefault(url, title.split(': ')[0].strip() if len(title.split(': ')[0]) >= 12 else title)
    h1 = next((t for k, t, _ in p.items if k == 'h1'), title)
    if desc:
        out.append({'u': url, 't': h1, 'h': 'Summary', 'x': html.unescape(desc.group(1))})
    head, anchor, words, faq = h1, '', [], False

    def emit():
        nonlocal words
        text = ' '.join(words).strip()
        if len(text.split()) >= MIN_WORDS or (faq and text):
            out.append({'u': url + (('#' + anchor) if anchor else ''), 't': h1, 'h': head, 'x': text})
        words = []

    for kind, text, anc in p.items:
        if kind in ('h1', 'h2', 'h3', 'h5'):
            emit()
            head, anchor, faq = text, anc, kind == 'h5'
            if faq:
                words = ['Q: ' + text, 'A:']
            continue
        if kind == 'h4':
            words.append(text + ':')
            continue
        words.append(text)
        if len(' '.join(words).split()) > MAX_WORDS and not faq:
            emit()
    emit()
    # drop exact duplicates (repeated cards, legal boilerplate)
    seen, uniq = set(), []
    for c in out:
        k = (c['u'].split('#')[0], c['x'][:160])
        if k not in seen:
            seen.add(k); uniq.append(c)
    return uniq


def main():
    pages = sorted(p.replace('\\', '/') for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True))
    pages = [os.path.relpath(p, ROOT).replace('\\', '/') for p in pages]
    pages = [p for p in pages if p not in SKIP_PAGES and not p.startswith(SKIP_DIRS)]
    chunks = []
    for p in pages:
        chunks += chunks_for(p)
    for i, c in enumerate(chunks):
        c['i'] = i
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    urls = {c['u'].split('#')[0] for c in chunks}
    data = {'version': 1, 'pages': len(urls), 'names': {u: n for u, n in NAMES.items() if u in urls}, 'chunks': chunks}
    open(OUT, 'w', encoding='utf-8', newline='\n').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    return f"rag-index {len(chunks)} chunks from {data['pages']} pages, {os.path.getsize(OUT) // 1024} KB"


if __name__ == '__main__':
    print(main())
