#!/usr/bin/env python3
"""Import a markdown archive of a blog/site into a vault as immutable raw notes.

One note per document: <vault>/<raw-prefix>.<year>.<slug>.md (flat, Dendron-style).
- Matches each archive file to an optional URL index CSV (title,date,url) by
  normalised title, then date, to recover the canonical URL and a stable id.
- Writes vault-style frontmatter (id/title/desc/updated/created) plus
  `type: source` and `sources: ['<url>']` unless --no-extra-fields.
- Prepends an attribution line, rewrites links between documents to wikilinks,
  rewrites /assets/ image paths to /assets/<source>/, optionally copies assets.
- Never overwrites: existing notes and assets are skipped (exclusive create).

Usage:
  import_markdown_archive.py --archive DIR --vault DIR --source NAME
      [--index pages.csv] [--id-regex '/articles/(\\d+)\\.html']
      [--site-regex 'https?://(?:www\\.)?example\\.com/articles/(\\d+)\\.html']
      [--attribution '> Source: {url} · Author: NAME · personal study only']
      [--copy-assets] [--no-extra-fields] [--dry-run]
Prints a JSON report (counts, unmapped files, examples). Always run --dry-run first.
"""
import argparse, csv, hashlib, html, json, os, random, re, shutil, string, time, unicodedata
from datetime import datetime
from urllib.parse import unquote


def rid():
    return ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(23))


def norm(t):
    t = unicodedata.normalize('NFKC', html.unescape(html.unescape(t)))
    return re.sub(r'[\s"“”\'‘’「」:：\-–—_/\\?？!！.,，。·()（）\[\]【】<>《》]+', '', t).lower()


def yq(s):
    return "'" + s.replace("'", "''") + "'"


def first_sentence(body):
    for line in body.splitlines():
        s = line.strip()
        if not s or s.startswith(('#', '>', '|', '```', '* [', '- [', '<')):
            continue
        s = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', s)
        s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
        s = re.sub(r'[*_`]', '', s).strip()
        if len(s) < 8:
            continue
        m = re.search(r'^(.{8,}?[。！？.!?])(\s|$)', s)
        return (m.group(1) if m else s)[:120]
    return ''


def parse_doc(text, fn):
    """Return (title, date or None, body without archive frontmatter/title)."""
    title, date, body = None, None, text
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if m:
        for l in m.group(1).splitlines():
            if ':' in l:
                k, v = l.split(':', 1)
                k, v = k.strip().lower(), v.strip().strip('\'"')
                if k == 'title': title = v
                elif k == 'date': date = v[:10]
        body = text[m.end():]
    lines = body.splitlines()
    if not title and lines and lines[0].startswith('# '):
        title = lines[0][2:].strip()
    if not date:
        dm = re.search(r'^>?\s*date:\s*(\d{4}-\d{2}-\d{2})', body, re.M | re.I)
        date = dm.group(1) if dm else None
    return html.unescape(title or os.path.splitext(fn)[0]), date, body


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--archive', required=True)
    ap.add_argument('--vault', required=True)
    ap.add_argument('--source', required=True, help='short source name, e.g. myblog -> raw.myblog.*')
    ap.add_argument('--raw-prefix', default=None, help='default raw.<source>')
    ap.add_argument('--index', help='CSV title,date,url (titles may contain commas)')
    ap.add_argument('--id-regex', default=r'/articles/(\d+)\.html', help='extracts the stable id from a URL')
    ap.add_argument('--site-regex', default=None, help='absolute site links to rewrite; group 1 = id')
    ap.add_argument('--attribution', default='> Source: {url} · personal study only, non-commercial')
    ap.add_argument('--copy-assets', action='store_true', help='copy <archive>/assets -> <vault>/assets/<source>')
    ap.add_argument('--no-extra-fields', action='store_true', help='omit type/sources frontmatter')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    prefix = a.raw_prefix or 'raw.' + a.source
    id_re = re.compile(a.id_regex)

    by_title, by_date = {}, {}
    if a.index:
        with open(a.index, encoding='utf-8') as f:
            for row in csv.reader(f):
                if len(row) < 3: continue
                title, date, url = ','.join(row[:-2]), row[-2], row[-1]
                by_title.setdefault(norm(title), []).append((date, url))
                by_date.setdefault(date, []).append((title, url))

    docs = []
    for root, dirs, files in os.walk(a.archive):
        dirs[:] = sorted(d for d in dirs if not d.startswith('.') and d != 'assets')
        for fn in sorted(files):
            if fn.endswith('.md') and fn.lower() not in ('readme.md', 'license.md'):
                docs.append(os.path.join(root, fn))

    plan, unmapped, used = [], [], set()
    for path in docs:
        rel = os.path.relpath(path, a.archive)
        fn = os.path.basename(path)
        text = open(path, encoding='utf-8').read()
        title, date, body = parse_doc(text, fn)
        url = None
        cands = by_title.get(norm(title), [])
        if len(cands) == 1: url = cands[0][1]
        elif cands and date: url = next((u for d_, u in cands if d_ == date), cands[0][1])
        if not url and date and len(by_date.get(date, [])) == 1: url = by_date[date][0][1]
        year = (date or '')[:4]
        if not year.isdigit():
            ym = re.search(r'(?:^|/)((?:19|20)\d{2})(?:/|$)', rel)
            year = ym.group(1) if ym else 'undated'
        mid = id_re.search(url or '')
        if mid:
            slug = mid.group(1).lower()
        else:
            base = os.path.splitext(fn)[0]
            slug = re.sub(r'[^a-z0-9]+', '-', base.lower()).strip('-')
            if not slug or not re.fullmatch(r'[\x00-\x7f]+', base):
                slug = 'x-' + hashlib.sha1(title.encode()).hexdigest()[:8]
            unmapped.append(rel)
        name = f'{prefix}.{year}.{slug}'
        if name in used: name += '-' + hashlib.sha1(rel.encode()).hexdigest()[:4]
        used.add(name)
        plan.append(dict(rel=rel, title=title, date=date, url=url, name=name, body=body))

    file_map = {'/' + p['rel']: p['name'] for p in plan}
    id_map = {}
    for p in plan:
        m = id_re.search(p['url'] or '')
        if m: id_map[m.group(1).lower()] = p['name']
    site_re = re.compile(a.site_regex) if a.site_regex else None

    def link_sub(m, here):
        label, target = m.group(1), m.group(2).strip()
        tgt = unquote(target.split()[0].strip('<>').split('#')[0])
        if tgt.startswith('./'): tgt = tgt[1:]
        if tgt and not tgt.startswith(('/', 'http')):  # relative to the current file
            tgt = '/' + os.path.normpath(os.path.join(os.path.dirname(here), tgt))
        name = file_map.get(tgt)
        if not name and site_re:
            mm = site_re.match(tgt)
            if mm: name = id_map.get(mm.group(1).lower())
        if not name: return m.group(0)
        label = label.replace('|', '/').replace('[', '').replace(']', '').strip()
        return f'[[{name}|{label}]]' if label else f'[[{name}]]'

    now = int(time.time() * 1000)
    stats = dict(total=len(plan), unmapped=len(unmapped), written=0, skipped_existing=0, wikilinks=0)
    for p in plan:
        body = p['body']
        body = body.replace('](/assets/', f'](/assets/{a.source}/')
        body = re.sub(r'(?<!!)\[([^\]\n]*)\]\(([^)\n]+)\)', lambda m: link_sub(m, p['rel']), body)
        stats['wikilinks'] += body.count('[[' + prefix + '.')
        created = now
        if p['date']:
            try: created = int(datetime.fromisoformat(p['date']).timestamp() * 1000)
            except ValueError: pass
        fm = ['---', f'id: {rid()}', f'title: {yq(p["title"])}', f'desc: {yq(first_sentence(body))}',
              f'updated: {now}', f'created: {created}']
        if not a.no_extra_fields:
            fm += ['type: source', f'sources: [{yq(p["url"]) if p["url"] else ""}]']
        fm += ['---', '']
        out = '\n'.join(fm) + a.attribution.format(url=p['url'] or '(original URL unknown)') + '\n\n' + body.strip('\n') + '\n'
        dest = os.path.join(a.vault, p['name'] + '.md')
        if os.path.exists(dest):
            stats['skipped_existing'] += 1; continue
        if not a.dry_run:
            with open(dest, 'x', encoding='utf-8') as f: f.write(out)
        stats['written'] += 1

    if a.copy_assets:
        src, dst = os.path.join(a.archive, 'assets'), os.path.join(a.vault, 'assets', a.source)
        copied = skipped = 0
        for root, _, files in os.walk(src):
            for fn in files:
                if fn == '.DS_Store': continue
                s = os.path.join(root, fn); t = os.path.join(dst, os.path.relpath(s, src))
                if os.path.exists(t): skipped += 1; continue
                if not a.dry_run:
                    os.makedirs(os.path.dirname(t), exist_ok=True); shutil.copy2(s, t)
                copied += 1
        stats.update(assets_copied=copied, assets_skipped_existing=skipped)

    stats['dry_run'] = a.dry_run
    stats['unmapped_files'] = unmapped[:100]
    stats['examples'] = [(p['title'], p['name'], p['url']) for p in plan[:5]]
    print(json.dumps(stats, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
