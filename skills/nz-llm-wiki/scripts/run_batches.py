#!/usr/bin/env python3
"""Run themed ingest batches into the wiki (idempotent, resumable).

Each batch module (see templates/batch_template.py) declares BATCH, THEMES, LABEL,
DEFAULT_HUBS, POSTS, CONCEPTS and optionally NEW_CATEGORIES, EXTENDS, PEOPLE,
OVERVIEW, FLAGS. For each batch this script:
  concept pages -> one source summary per raw note in the batch's themes ->
  extends -> people/overview bullets -> category parents, source parent, index ->
  progress line in raw.<source> -> one wiki.log entry -> progress.json.

Usage:
  run_batches.py --vault DIR --source NAME --work DIR [--people wiki.people.x] [--author NAME] b05_topic [b06_topic ...]
--work holds themes.json ({"<raw key>": "<theme>"}, key = note name after raw.<source>.),
optional labels.json ({"<category>": "<label>"}), batches/<module>.py, and progress.json (written).
Back up the vault (commit or copy) and try it on a copy of the vault first.
"""
import argparse, importlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import wiki_lib as lib


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--vault', required=True); ap.add_argument('--source', required=True)
    ap.add_argument('--work', required=True); ap.add_argument('--people', default=None)
    ap.add_argument('--author', default=''); ap.add_argument('batches', nargs='+')
    a = ap.parse_args()
    labels_p = os.path.join(a.work, 'labels.json')
    lib.configure(a.vault, a.source, json.load(open(labels_p, encoding='utf-8')) if os.path.exists(labels_p) else {})
    sys.path.insert(0, os.path.join(a.work, 'batches'))
    themes = json.load(open(os.path.join(a.work, 'themes.json'), encoding='utf-8'))
    prog_p = os.path.join(a.work, 'progress.json')
    prog = json.load(open(prog_p)) if os.path.exists(prog_p) else {'done': [], 'failed': []}
    total = len(themes)

    for modname in a.batches:
        print('===== %s' % modname)
        try:
            b = importlib.import_module(modname)
            for cat in getattr(b, 'NEW_CATEGORIES', []): lib.ensure_category_in_agents(cat)
            for c in b.CONCEPTS: lib.create(*c)
            keys = sorted(k for k, t in themes.items() if t in b.THEMES)
            made = 0
            for k in keys:
                if not lib.exists(lib.R(k)): print('  !! raw note missing:', lib.R(k)); continue
                hubs, pts, dated = b.POSTS.get(k, (None, None, None))
                if lib.make_source(k, b.LABEL, hubs or b.DEFAULT_HUBS, pts, dated, author=a.author): made += 1
            for e in getattr(b, 'EXTENDS', []): lib.extend(*e)
            if a.people and lib.exists(a.people):
                if getattr(b, 'PEOPLE', None):
                    lib.add_to_section(a.people, 'Recurring themes', b.PEOPLE, [lib.R(k) for k in getattr(b, 'PEOPLE_SRC', [])])
                lib.add_to_section(a.people, 'Pages drawing on their work', ['- [[%s]]' % c[0] for c in b.CONCEPTS])
            for sec, lines in getattr(b, 'OVERVIEW', {}).items(): lib.add_to_section('wiki.overview', sec, lines)

            if modname not in prog['done']: prog['done'].append(modname)
            done_themes = set()
            for m in prog['done']: done_themes |= set(importlib.import_module(m).THEMES)
            ingested = sum(1 for t in themes.values() if t in done_themes)
            line = ('- **Ingest progress:** %d batches, %d of %d sources ingested (as of %s). Done: %s. See [[wiki.log]].'
                    % (len(prog['done']), ingested, total, lib.TODAY, ', '.join(prog['done'])))
            lib.build_category_parents(); lib.build_index('%d of %d sources ingested' % (ingested, total)); lib.set_progress(line)
            ext = [e[0] for e in getattr(b, 'EXTENDS', [])]
            lib.append_log('\n'.join([
                '## %s — ingest: %s batch %s (%s)' % (lib.TODAY, a.source, b.BATCH, b.LABEL),
                '- Sources: %d raw notes in theme(s) %s; %d new source summaries (see [[wiki.source.%s]]).' % (len(keys), ', '.join(b.THEMES), made, a.source),
                '- Concept pages created: ' + (', '.join('[[%s]]' % c[0] for c in b.CONCEPTS) or 'none'),
                '- Extended: ' + (', '.join('[[%s]]' % e for e in dict.fromkeys(ext)) or 'none') + '; regenerated [[wiki.index]] and category parents.',
                '- Flags: ' + getattr(b, 'FLAGS', 'none'),
                '- Progress: %d of %d sources ingested.' % (ingested, total)]))
            json.dump(prog, open(prog_p, 'w'), indent=1)
            lib.report()
        except Exception as ex:  # record and continue with the next batch
            import traceback; traceback.print_exc()
            prog.setdefault('failed', []).append('%s: %s' % (modname, ex)); json.dump(prog, open(prog_p, 'w'), indent=1)
            lib.report()


if __name__ == '__main__':
    main()
