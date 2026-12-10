#!/usr/bin/env python3
"""Copy the modern AU's docs out of a claude.ai data export into this folder.

Usage (run from the `Modern AU` folder):

    python3 tools/import_project_docs.py SOURCE [--dry-run] [--force]

SOURCE can be:
  * martin-modern-au-docs.json, the file downloaded from the Project's
    own docs list on claude.ai (each doc carries a sha256, which is checked),
  * the data-export .zip from claude.ai (Settings > Privacy > Export data),
  * the projects.json file from inside it, or
  * a folder of .md files, if the docs were saved some other way.

What it does, for every row of tools/file-manifest.csv:
  * finds the doc by file name (folders and the `claude/` prefix are ignored);
  * copies its text exactly, byte for byte, apart from one change: it adds
    `line:` and `kind:` (and `alternate_of:` / `continues_piece:` where the
    manifest has them) at the end of the front matter, if they aren't
    already there. Nothing else in the file is touched;
  * writes it to the folder the manifest names.

It never overwrites an existing file unless you pass --force, and it ends
with a report: how many were placed, which manifest rows had no matching
doc, and which docs in the source weren't in the manifest.

The format of projects.json is not documented. The script looks for any
object with a file name ending in .md and a text `content`, inside the
project called "Martin-modern-AU" if it can find one, and checks each
doc against its sha256 when the source has one. If the report says
nothing was found, open projects.json, look at how a doc is stored, and
adjust find_docs_in_json() below.
"""
import argparse, csv, hashlib, io, json, os, sys, zipfile
from pathlib import Path

PROJECT_NAME = 'Martin-modern-AU'
ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / 'tools' / 'file-manifest.csv'


def basename(p):
    return p.replace('\\', '/').split('/')[-1]


def find_docs_in_json(data):
    """Return {basename: content} for every .md doc found in the export JSON."""
    found = {}

    def walk(obj, in_project):
        if isinstance(obj, dict):
            name = obj.get('name') or obj.get('title') or ''
            here = in_project or name == PROJECT_NAME
            fname = obj.get('filename') or obj.get('file_name') or obj.get('path') or ''
            content = obj.get('content')
            if isinstance(fname, str) and fname.endswith('.md') and isinstance(content, str):
                sha = obj.get('sha256')
                if sha and hashlib.sha256(content.encode('utf-8')).hexdigest() != sha:
                    sys.exit(f'Checksum mismatch for {fname}: the export is damaged. Re-download it.')
                found.setdefault(here, {})[basename(fname)] = content
            for v in obj.values():
                walk(v, here)
        elif isinstance(obj, list):
            for v in obj:
                walk(v, in_project)

    walk(data, False)
    # Prefer docs inside the named project; fall back to everything found.
    return found.get(True) or found.get(False) or {}


def load_source(src):
    src = Path(src)
    if src.is_dir():
        return {p.name: p.read_text(encoding='utf-8') for p in src.rglob('*.md')}
    if src.suffix == '.zip':
        with zipfile.ZipFile(src) as z:
            names = [n for n in z.namelist() if n.endswith('projects.json')]
            if not names:
                sys.exit('No projects.json in that zip.')
            return find_docs_in_json(json.loads(z.read(names[0]).decode('utf-8')))
    if src.suffix == '.json':
        return find_docs_in_json(json.loads(src.read_text(encoding='utf-8')))
    sys.exit(f'Don\'t know how to read {src}')


def add_fields(text, fields):
    """Append missing `key: value` lines to the end of the YAML front matter."""
    if not fields:
        return text
    nl = '\r\n' if '\r\n' in text.split('\n', 1)[0] + '\n' else '\n'
    if not text.startswith('---'):
        sys.stderr.write('  (no front matter; adding one)\n')
        head = ''.join(f'{k}: {v}{nl}' for k, v in fields)
        return f'---{nl}{head}---{nl}{nl}' + text
    first_end = text.index('\n') + 1
    close = text.find(f'{nl}---', first_end - len(nl))
    if close == -1:
        sys.exit('Front matter has no closing ---')
    block = text[first_end:close + len(nl)]
    existing = {line.split(':', 1)[0].strip() for line in block.splitlines() if ':' in line}
    extra = ''.join(f'{k}: {v}{nl}' for k, v in fields if k not in existing)
    insert_at = close + len(nl)
    return text[:insert_at] + extra + text[insert_at:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('source')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--force', action='store_true')
    a = ap.parse_args()

    docs = load_source(a.source)
    print(f'{len(docs)} .md docs found in source.')
    rows = list(csv.DictReader(open(MANIFEST, encoding='utf-8')))
    wanted = set()
    placed, skipped, missing = 0, 0, []
    for r in rows:
        name = basename(r['project_path'])
        wanted.add(name)
        folder = r['folder']
        if folder.startswith('(stays behind'):
            continue
        dest = ROOT / folder / name if folder else ROOT / name
        if name not in docs:
            missing.append(name)
            continue
        text = docs[name]
        fields = []
        if r['line']:
            fields.append(('line', r['line']))
        if r['kind']:
            fields.append(('kind', r['kind']))
        if r['kind'] == 'alternate':
            fields.append(('alternate_of', r['relates_to']))
        if r['kind'] == 'continuation':
            fields.append(('continues_piece', r['relates_to']))
        out = add_fields(text, fields)
        if dest.exists() and not a.force:
            print(f'  exists, skipped: {dest.relative_to(ROOT)}')
            skipped += 1
            continue
        if not a.dry_run:
            dest.parent.mkdir(parents=True, exist_ok=True)
            with open(dest, 'w', encoding='utf-8', newline='') as f:
                f.write(out)
        placed += 1

    unexpected = sorted(set(docs) - wanted)
    print(f'\nPlaced: {placed}{" (dry run)" if a.dry_run else ""}   Skipped (already there): {skipped}')
    print(f'Manifest rows with no doc in the source ({len(missing)}):')
    for m in missing:
        print('  ', m)
    print(f'Docs in the source not in the manifest ({len(unexpected)}):')
    for u in unexpected:
        print('  ', u)


if __name__ == '__main__':
    main()
