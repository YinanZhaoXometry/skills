#!/usr/bin/env python3
"""Report-only lint for the wiki.* layer of a flat vault. Prints JSON; changes nothing.

Usage: lint_wiki.py --vault DIR [--raw-prefix raw.myblog] [--required id,title,desc,updated,created]
Checks: broken wikilinks, orphans, concept pages missing from wiki.index, raw notes
never cited, frontmatter validity, page counts by type/category, callout counts.
"""
import argparse, collections, json, os, re


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--vault', required=True); ap.add_argument('--raw-prefix', default='raw.')
    ap.add_argument('--required', default='id,title,desc,updated,created')
    a = ap.parse_args()
    V = a.vault; req = [f for f in a.required.split(',') if f]
    files = {f[:-3] for f in os.listdir(V) if f.endswith('.md')}
    wiki = sorted(n for n in files if n.startswith('wiki.'))
    link_re = re.compile(r'\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]')
    broken = collections.defaultdict(set); inbound = collections.Counter(); bodies = {}
    for n in wiki:
        t = open(os.path.join(V, n + '.md'), encoding='utf-8').read(); bodies[n] = t
        scan = re.sub(r'```.*?```', '', t, flags=re.S); scan = re.sub(r'`[^`\n]*`', '', scan)
        for m in link_re.finditer(scan):
            tgt = m.group(1).strip()
            if tgt not in files: broken[n].add(tgt)
            elif tgt != n: inbound[tgt] += 1
    orphans = [n for n in wiki if inbound[n] == 0 and n != 'wiki.index']
    idx = bodies.get('wiki.index', '')
    not_in_index = [n for n in wiki if n.startswith('wiki.concept.') and '[[%s]]' % n not in idx]

    def fmeta(t):
        m = re.match(r'---\n(.*?)\n---\n', t, re.S)
        return dict(l.split(':', 1) for l in m.group(1).splitlines() if ':' in l) if m else None
    bad_fm = []
    for n, t in bodies.items():
        meta = fmeta(t)
        missing = req if meta is None else [f for f in req if f not in meta]
        if meta and 'id' in meta and not re.fullmatch(r'\s*[a-z0-9]{23}\s*', meta['id']): missing = missing + ['id-format']
        if missing: bad_fm.append({n: missing})
    types = collections.Counter((fmeta(t) or {}).get('type', '?').strip() for t in bodies.values())
    cats = collections.Counter(n.split('.')[2] for n in wiki if n.startswith('wiki.concept.') and n.count('.') >= 3)
    contra = {n: t.count('[!warning] Contradiction') for n, t in bodies.items() if '[!warning] Contradiction' in t}
    dated = {n: t.count('[!note] Dated') for n, t in bodies.items() if '[!note] Dated' in t}
    rp = a.raw_prefix.rstrip('.') + '.'
    raw_all = {n for n in files if n.startswith(rp) and n.count('.') > rp.count('.')}
    cited = set(link_re.findall('\n'.join(bodies.values())))
    cited |= {s.strip().strip("'") for t in bodies.values() for s in ((fmeta(t) or {}).get('sources', '').strip(' []').split(','))}
    uncited = sorted(raw_all - cited)
    out = dict(wiki_pages=len(wiki), by_type=types, concept_pages_by_category=cats,
               thin_categories=sorted(c for c, k in cats.items() if k <= 3),
               n_broken=sum(len(v) for v in broken.values()), broken_links={k: sorted(v) for k, v in broken.items()},
               orphans=orphans, concept_not_in_index=not_in_index,
               raw_notes=len(raw_all), n_raw_uncited=len(uncited), raw_uncited=uncited[:50],
               bad_frontmatter=bad_fm, contradiction_callouts=sum(contra.values()), contradiction_pages=sorted(contra),
               dated_callouts=sum(dated.values()), dated_pages=len(dated))
    print(json.dumps(out, ensure_ascii=False, indent=1, default=dict))


if __name__ == '__main__':
    main()
