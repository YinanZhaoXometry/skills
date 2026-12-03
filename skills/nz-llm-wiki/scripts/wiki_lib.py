"""Helpers for writing an LLM Wiki in a flat (Dendron-style) markdown vault.

Safety model:
- raw.* notes are never written here.
- create() refuses to overwrite; extend()/add_to_section() are idempotent;
  append_log() skips an entry whose header already exists.
- Generated navigation (index, category parents, source parent) is fully
  regenerated and says so in its body.
Frontmatter: id/title/desc/updated/created + type/sources (see AGENTS.md).
Call configure() first.
"""
import glob, json, os, random, re, string, time
from datetime import date, datetime

V = None            # vault path
SOURCE = None       # source name, e.g. 'myblog' -> raw.myblog.*, wiki.source.myblog.*
LABELS = {}         # category -> human label (optional)
NOW = int(time.time() * 1000)
TODAY = date.today().isoformat()
LOG = {'created': [], 'refused': [], 'updated': []}

GUEST_RE = re.compile(r'guest post|contributed by|投递|供稿|投稿', re.I)
TRANS_RE = re.compile(r'translated from|translation of|original article|译自|翻译|译者|译文|英文原文|原文链接|编译', re.I)


def configure(vault, source, labels=None):
    global V, SOURCE, LABELS
    V, SOURCE, LABELS = vault, source, labels or {}


# ---------------- note I/O ----------------
def rid(): return ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(23))
def yq(s): return "'" + str(s).replace("'", "''") + "'"
def unq(s): return s.strip().strip("'").replace("''", "'")
def P(n): return os.path.join(V, n + '.md')
def exists(n): return os.path.exists(P(n))
def R(k): return 'raw.%s.%s' % (SOURCE, k)


def fm(title, desc, typ, sources, id_=None, created=None):
    return ("---\nid: %s\ntitle: %s\ndesc: %s\nupdated: %d\ncreated: %s\ntype: %s\nsources: [%s]\n---\n\n"
            % (id_ or rid(), yq(title), yq(desc), NOW, created or NOW, typ, ', '.join(sources)))


def read(n):
    t = open(P(n), encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---\n', t, re.S)
    meta = {}
    if not m: return meta, t
    for l in m.group(1).splitlines():
        if ': ' in l: k, v = l.split(': ', 1); meta[k] = v
    return meta, t[m.end():]


def srclist(meta): return [s.strip().strip("'") for s in meta.get('sources', '[]').strip('[]').split(',') if s.strip()]


def create(n, title, desc, typ, sources, body):
    """Create a wiki page. Refuses (and records) if it already exists."""
    if not n.startswith('wiki.'): raise ValueError('wiki_lib only writes wiki.* notes: ' + n)
    if exists(n): LOG['refused'].append(n); return False
    with open(P(n), 'x', encoding='utf-8') as f: f.write(fm(title, desc, typ, sources) + body.strip('\n') + '\n')
    LOG['created'].append(n); return True


def rewrite_own(n, title, desc, typ, sources, body):
    """Fully rewrite a generated page, keeping id and created."""
    meta, _ = read(n)
    with open(P(n), 'w', encoding='utf-8') as f:
        f.write(fm(title, desc, typ, sources, meta.get('id'), meta.get('created')) + body.strip('\n') + '\n')
    LOG['updated'].append(n)


def save(n, meta, body, add_sources=()):
    srcs = srclist(meta)
    for s in add_sources:
        if s not in srcs: srcs.append(s)
    with open(P(n), 'w', encoding='utf-8') as f:
        f.write(fm(unq(meta.get('title', n)), unq(meta.get('desc', '')), meta.get('type', 'concept'), srcs,
                   meta.get('id'), meta.get('created')) + body.strip('\n') + '\n')
    LOG['updated'].append(n)


def extend(n, add_sources, marker, text):
    """Append a section once; idempotent via an invisible %% marker %% comment."""
    if not exists(n): print('  !! extend target missing:', n); return
    meta, body = read(n); tag = '%% ' + marker + ' %%'
    if tag in body: return
    save(n, meta, body.rstrip('\n') + '\n\n' + tag + '\n' + text.strip('\n') + '\n', add_sources)


def add_to_section(n, heading, lines, add_sources=()):
    """Append bullet lines to the end of '## heading' (created if missing), skipping lines already present."""
    if not exists(n): print('  !! section target missing:', n); return
    meta, body = read(n); new = [l for l in lines if l not in body]
    if not new and all(s in srclist(meta) for s in add_sources): return
    parts = re.split(r'(?m)^(## .*)$', body)
    for i in range(1, len(parts), 2):
        if parts[i].strip() == '## ' + heading:
            parts[i + 1] = parts[i + 1].rstrip('\n') + '\n' + '\n'.join(new) + '\n\n'; break
    else:
        parts += ['\n## ' + heading + '\n', '\n'.join(new) + '\n']
    save(n, meta, ''.join(parts), add_sources)


def append_log(text):
    """Append an entry to wiki.log unless an entry with the same header exists."""
    hdr = text.strip('\n').splitlines()[0]
    if hdr in open(P('wiki.log'), encoding='utf-8').read(): print('  log entry already present, skipped'); return
    with open(P('wiki.log'), 'a', encoding='utf-8') as f: f.write('\n' + text.strip('\n') + '\n')
    LOG['updated'].append('wiki.log')


# ---------------- raw parsing ----------------
def clean(s):
    s = re.sub(r'\[!\[[^\]]*\]\([^)]*\)\]\([^)]*\)', '', s)
    s = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', s)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'\[\[([^\]|]*)(\|[^\]]*)?\]\]', r'\1', s)
    s = re.sub(r'<[^>]+>', '', s).replace('\\', '')
    s = re.sub(r'[*_`#>]+', '', s)
    return re.sub(r'\s+', ' ', s).strip()


def short(s, n): return s if len(s) <= n else s[:n].rstrip() + '…'


def raw_info(k):
    """Title, url, date, headings, lead paragraph, guest/translation flags for raw note k."""
    meta, body = read(R(k))
    um = re.search(r'https?://[^\s\'\]]+', meta.get('sources', '')) or re.search(r'https?://\S+', body[:400])
    url = um.group(0).rstrip("')]") if um else ''
    d = re.search(r'^>?\s*date:\s*(\d{4}-\d{2}-\d{2})', body, re.M | re.I)
    if d: dt = d.group(1)
    elif meta.get('created', '').isdigit(): dt = datetime.fromtimestamp(int(meta['created']) / 1000).date().isoformat()
    else: dt = k[:4]
    nocode = re.sub(r'```.*?```', '', body, flags=re.S)
    heads = [clean(h) for h in re.findall(r'^#{2,4}\s+(.+)$', nocode, re.M)]
    heads = [h for h in heads if h and len(h) < 60][:14]
    paras = []
    for p in re.split(r'\n\s*\n', nocode):
        p = p.strip()
        if not p or p.startswith(('#', '>', '---')): continue  # headings, attribution/date quotes, rules
        c = clean(p)
        if len(c) >= 15: paras.append(c)
    head = body[:1500]
    guest = bool(GUEST_RE.search(head))
    trans = (not guest) and bool(TRANS_RE.search(head))
    return dict(title=unq(meta.get('title', k)), url=url, date=dt, heads=heads,
                lead=paras[0] if paras else unq(meta.get('desc', '')), guest=guest, trans=trans)


def src_name(k): return 'wiki.source.%s.%s' % (SOURCE, k.replace('.', '-'))


def make_source(k, theme_label, hubs, points=None, dated=None, dup_of=None, author='', extra=''):
    """Create wiki.source.<source>.<k>. Without points, writes an extractive gist labelled not hand-reviewed."""
    i = raw_info(k); n = src_name(k)
    who = 'guest post' if i['guest'] else ('translated/adapted' if i['trans'] else (author or SOURCE))
    lines = ['# %s — summary' % i['title'], '',
             '- **Source:** [[%s]] · %s, %s%s' % (R(k), who, i['date'], (' · <%s>' % i['url']) if i['url'] else ''),
             '- **Theme:** %s' % theme_label]
    if hubs: lines.append('- **See:** ' + ' · '.join('[[%s]]' % h for h in hubs))
    if dup_of: lines.append('- Near-duplicate of [[%s]] in the raw mirror; summarised once here.' % R(dup_of))
    lines.append('')
    if points:
        lines += ['## Key points'] + ['- ' + p for p in points]
    else:
        lines += ['## Gist', '> ' + short(i['lead'], 240)]
        if len(i['heads']) >= 2: lines += ['', '## Outline'] + ['- ' + h for h in i['heads'][:12]]
        lines += ['', '_Extractive summary (lead + outline), not hand-reviewed. Read the raw note for detail._']
    if dated: lines += ['', '> [!note] Dated', '> ' + dated]
    if extra: lines += ['', extra.strip('\n')]
    desc = short('%s %s: %s' % (SOURCE, i['date'][:4], clean(points[0]) if points else i['lead']), 110)
    return create(n, i['title'], desc, 'source-summary', [R(k)] + ([R(dup_of)] if dup_of else []), '\n'.join(lines))


# ---------------- generated navigation ----------------
def pages(prefix):
    out = []
    for f in sorted(glob.glob(os.path.join(V, glob.escape(prefix) + '*.md'))):
        n = os.path.basename(f)[:-3]
        meta, body = read(n); out.append((n, unq(meta.get('title', n)), unq(meta.get('desc', '')), body))
    return out


def categories():
    cats = sorted({os.path.basename(f)[:-3].split('.')[2] for f in glob.glob(os.path.join(V, 'wiki.concept.*.*.md'))})
    order = list(LABELS)
    return sorted(cats, key=lambda c: (order.index(c) if c in order else len(order), c))


def label(cat): return LABELS.get(cat, cat.replace('-', ' ').capitalize())


def build_category_parents():
    for cat in categories():
        kids = pages('wiki.concept.%s.' % cat)
        n = 'wiki.concept.' + cat
        body = ('# %s — category index\n\nParent note for `wiki.concept.%s.*` (generated; edit the child pages, not this list).\n\n'
                % (label(cat), cat)) + '\n'.join('- [[%s]] — %s' % (k, d) for k, t, d, _ in kids)
        (rewrite_own if exists(n) else create)(n, label(cat), 'Category index: ' + label(cat), 'namespace', [], body)


def theme_of(body):
    m = re.search(r'^- \*\*Theme:\*\* (.+)$', body, re.M); return m.group(1).strip() if m else 'Other'


def build_source_parent():
    srcs = pages('wiki.source.%s.' % SOURCE); groups = {}
    for n, t, d, b in srcs: groups.setdefault(theme_of(b), []).append((n, t))
    body = ['# %s source summaries' % SOURCE, '', 'One summary per ingested source (%d), grouped by theme (generated).' % len(srcs), '']
    for g in sorted(groups):
        body += ['## %s (%d)' % (g, len(groups[g]))] + ['- [[%s]] — %s' % (n, t) for n, t in groups[g]] + ['']
    n = 'wiki.source.' + SOURCE
    (rewrite_own if exists(n) else create)(n, '%s source summaries' % SOURCE, 'Index of all %s source summaries by theme' % SOURCE,
                                           'namespace', [], '\n'.join(body))
    return len(srcs), groups


def build_index(progress_line=''):
    out = ['# Wiki Index', '', 'Read this first when answering a query; regenerated on every ingest. Format: `- [[page]] — one-line summary`.', '',
           'Big picture: [[wiki.overview]] · change history: [[wiki.log]]', '',
           '## Concepts']
    for cat in categories():
        out.append('### %s — [[wiki.concept.%s]]' % (label(cat), cat))
        out += ['- [[%s]] — %s' % (k, d) for k, t, d, _ in pages('wiki.concept.%s.' % cat)] + ['']
    people = pages('wiki.people.')
    if people: out += ['## People'] + ['- [[%s]] — %s' % (k, d) for k, t, d, _ in people] + ['']
    nsrc, groups = build_source_parent()
    out += ['## Source summaries', '- [[wiki.source.%s]] — %d summaries, grouped by theme:' % (SOURCE, nsrc)]
    out += ['  - %s: %d' % (g, len(v)) for g, v in sorted(groups.items(), key=lambda x: -len(x[1]))] + ['']
    syn = pages('wiki.synthesis.') + pages('wiki.comparison.')
    if syn: out += ['## Comparisons & syntheses'] + ['- [[%s]] — %s' % (k, d) for k, t, d, _ in syn] + ['']
    out += ['## Raw sources', '- [[raw.%s]] — %s' % (SOURCE, progress_line or 'raw notes `raw.%s.*`' % SOURCE)]
    rewrite_own('wiki.index', 'Index', 'Catalogue of all wiki pages by category', 'index', [], '\n'.join(out))


def set_progress(line):
    """Replace the '- **Ingest progress:** ...' line in raw.<source> (the source's namespace note)."""
    n = 'raw.' + SOURCE
    if not exists(n): return
    meta, body = read(n)
    if re.search(r'(?m)^- \*\*Ingest progress:\*\*', body):
        new = re.sub(r'(?m)^- \*\*Ingest progress:\*\*.*$', lambda m: line, body)
    else:
        new = body.rstrip('\n') + '\n' + line + '\n'
    if new != body: save(n, meta, new)  # raw.<source> is the namespace note, not a raw source


def ensure_category_in_agents(cat):
    p = os.path.join(V, 'AGENTS.md'); a = open(p, encoding='utf-8').read()
    if '  - `%s`\n' % cat in a: return
    lst = re.search(r'- Concept categories:\n((?:  - `[^`]+`\n)+)', a)
    if not lst: print('  !! AGENTS.md has no "- Concept categories:" list; add', cat, 'by hand'); return
    open(p, 'w', encoding='utf-8').write(a.replace(lst.group(0), lst.group(0) + '  - `%s`\n' % cat))
    print('  AGENTS.md: added category', cat)


def report():
    print('  created %d, refused %d, updated: %s' % (len(LOG['created']), len(LOG['refused']), ', '.join(dict.fromkeys(LOG['updated']))))
    if LOG['refused']: print('  refused (already existed):', LOG['refused'][:20])
    for k in LOG: LOG[k] = []
