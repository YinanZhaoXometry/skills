#!/usr/bin/env python3
"""Clean Cloudflare email-obfuscation artifacts from raw notes (one-off, approved fix).

Scraped pages contain `[[email protected]](/cdn-cgi/l/email-protection#<hex>)`, which
Obsidian renders as a broken wikilink. With a hex payload the address is decoded
(first byte = XOR key); without one the text becomes `[email protected]`, escaped
outside code so it cannot form a link. Fenced and inline code are respected.

Usage: fix_cf_email.py --vault DIR --glob 'raw.<source>.*.md' [--dry-run]
Raw notes are otherwise immutable: run once with approval, then log it in wiki.log.
"""
import argparse, glob, json, os, re

PAT = re.compile(r'\[\[email(?:&#160;|\xa0| )protected\]\]\(/cdn-cgi/l/email-protection(?:#([0-9a-fA-F]+))?\)')


def decode(h):
    k = int(h[:2], 16)
    return ''.join(chr(int(h[i:i + 2], 16) ^ k) for i in range(2, len(h), 2))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--vault', required=True); ap.add_argument('--glob', required=True)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    stats = dict(files=0, total=0, decoded=0, in_code=0, in_prose=0); samples = []
    for f in sorted(glob.glob(os.path.join(a.vault, a.glob))):
        lines = open(f, encoding='utf-8').read().split('\n'); infence = False; changed = False
        for i, l in enumerate(lines):
            if l.lstrip().startswith(('```', '~~~')): infence = not infence; continue
            if '/cdn-cgi/l/email-protection' not in l: continue
            def rep(m, l=l, infence=infence):
                incode = infence or l[:m.start()].count('`') % 2 == 1
                stats['total'] += 1; stats['in_code' if incode else 'in_prose'] += 1
                if m.group(1):
                    stats['decoded'] += 1; return decode(m.group(1))
                return '[email protected]' if incode else '\\[email protected\\]'
            nl = PAT.sub(rep, l)
            if nl != l:
                if len(samples) < 6: samples.append((os.path.basename(f), l.strip()[:160], nl.strip()[:160]))
                lines[i] = nl; changed = True
        if changed:
            stats['files'] += 1
            if not a.dry_run: open(f, 'w', encoding='utf-8').write('\n'.join(lines))
    stats['dry_run'] = a.dry_run; stats['samples'] = samples
    print(json.dumps(stats, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
