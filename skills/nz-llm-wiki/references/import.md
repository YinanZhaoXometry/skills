# Importing raw sources

Goal: one immutable, attributed markdown note per source document, with internal links and images working inside the vault.

## 1. Find the best source

1. **An existing markdown archive** (search GitHub for "<site name> markdown", "<site> archive", memorial mirrors). Cheapest and cleanest.
2. **A mirror or Wayback snapshot** if the site is down. Often a mirror has a URL index (sitemap, `pages.csv` with `title,date,url`) even when its content is worse; use it to recover canonical URLs and IDs.
3. **Scraping** the live site only as a last resort, politely (rate-limit, robots.txt).

If the source will never change again (archived or author deceased), treat the import as one-time; otherwise design it to be re-runnable (it skips files that exist).

## 2. Map every document to a stable name and URL

- Join the archive files to the URL index by normalised title (NFKC, unescape HTML twice, strip punctuation and whitespace, lowercase), then disambiguate by date; fall back to "only post on that date".
- Derive the slug from the canonical URL ID (e.g. `/articles/<id>.html`) so links can be rewritten. Fallbacks: ASCII filename slug, else `x-<sha1(title)[:8]>`. Suffix a short hash on collisions.
- Watch for CSV quirks (titles with unquoted commas: take the last two columns as date and URL).
- Record unmapped files and report them.

## 3. Write each raw note

- Frontmatter in the vault's format, plus `type: source` and `sources: ['<original url>']` if the exception allows. `created` = publication date (epoch ms) when known. `desc` = first real sentence (skip headings, quotes, tables, TOC, images).
- First body line: an attribution/licence quote, e.g. `> Source: <url> · Author: <name> · <site> · personal study only, non-commercial`. Keep any licence text the archive carries.
- Keep the original body otherwise unchanged.
- Exclusive create (`open(path, 'x')`). Never overwrite.

## 4. Fix links, images and artifacts

- **Internal links** to other posts (relative archive paths or absolute site URLs) become `[[raw.<source>.<slug>|label]]`. Strip `|`, `[`, `]` from labels. Leave image links (`![`) and unmappable links alone.
- **Images**: copy the archive's assets into `assets/<source>/` (skip `.DS_Store`, never overwrite) and rewrite `](/assets/` to `](/assets/<source>/`. Report missing images.
- **Cloudflare email obfuscation** (`[[email protected]](/cdn-cgi/l/email-protection#<hex>)`): decode the hex (first byte is the XOR key) when present; otherwise replace with plain text, escaped outside code (`\[email protected\]`) so it never forms a wikilink. Track fenced and inline code separately. See `scripts/fix_cf_email.py`.
- **Duplicates**: the same post may exist twice (different filenames). Keep both raw notes (raw is immutable) but summarise once and mark the duplicate in the source summary.
- Other common artifacts: double-escaped HTML entities, WordPress shortcodes, broken TOC anchors, `&nbsp;` in titles.

## 5. Rehearse, then run

```bash
python3 scripts/import_markdown_archive.py --help
python3 scripts/import_markdown_archive.py --archive <dir> --index pages.csv --vault <vault> --source <name> --dry-run
```

Check the JSON report (total, unmapped, links rewritten, examples), run for real, then add `--copy-assets`. Write `raw.<source>.md` describing the source repo, URL index, naming, image location, import script and the copyright note, and log a `setup` entry.
