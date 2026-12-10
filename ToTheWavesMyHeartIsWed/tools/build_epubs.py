"""Build EPUBs from the line files in Modern AU and Waves-From-TSE.

Each line folder has a line file (00-Line <name>.md). Its "## Reading order"
section is the manifest for that line's book(s); see Waves-From-TSE/00-Line Map.md
section 3 for the conventions. This script reads every line file, checks that every
fiction file is listed exactly once, and builds one EPUB per book with pandoc.
It only rebuilds books whose files have changed.

    py -3 tools/build_epubs.py                    # build everything that changed
    py -3 tools/build_epubs.py --list             # list the books, word counts, and problems
    py -3 tools/build_epubs.py --check            # only check the line files
    py -3 tools/build_epubs.py --line acr-j       # build one line (by its `line:` value)
    py -3 tools/build_epubs.py --force            # rebuild even if nothing changed
    py -3 tools/build_epubs.py "Modern AU"        # only one folder

Needs Python 3.8+ and pandoc 3 on the PATH. Uses nothing outside the standard library.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                      # ToTheWavesMyHeartIsWed/
DEFAULT_FOLDERS = ['Modern AU', 'Waves-From-TSE']
AUTHOR = 'C.C.'
LANG = 'en-GB'
WORD_LIMIT = 135000                               # Kindle gets unstable above this
STATE_FILE = '.epub-build-state.json'
CSS = os.path.join(HERE, 'epub.css')

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')


# --------------------------------------------------------------------------- files

def read_text(path):
    with open(path, encoding='utf-8-sig') as fh:
        return fh.read().replace('\r\n', '\n').replace('\r', '\n')


def split_front_matter(text):
    """Return (dict of simple front-matter keys, body)."""
    if not text.startswith('---\n'):
        return {}, text
    end = re.search(r'\n---[ \t]*(\n|$)', text[3:])
    if not end:
        return {}, text
    fm_text = text[4:3 + end.start()]
    body = text[3 + end.end():]
    fm = {}
    for line in fm_text.split('\n'):
        m = re.match(r'^([A-Za-z_]+):\s?(.*)$', line)
        if m:
            fm[m.group(1)] = m.group(2).strip()
    return fm, body


class Folder:
    """One source folder: its fiction files (by stem) and its line files."""

    def __init__(self, path):
        self.path = path
        self.name = os.path.basename(path)
        self.stems = {}            # stem -> list of absolute paths
        self.line_files = []
        for d, dirs, files in os.walk(path):
            dirs[:] = [x for x in dirs if not x.startswith('.')]
            rel_dir = os.path.relpath(d, path).replace(os.sep, '/')
            for f in files:
                if not f.endswith('.md'):
                    continue
                full = os.path.join(d, f)
                if f.startswith('00-Line ') and not f.startswith('00-Line Map'):
                    self.line_files.append(full)
                elif f.startswith('00-') or f in ('README.md', 'CLAUDE.md'):
                    continue
                elif rel_dir.split('/')[0] in ('reference', 'tools'):
                    continue
                else:
                    self.stems.setdefault(f[:-3], []).append(full)

    def file(self, stem):
        return self.stems[stem][0]

    def rel(self, path):
        return os.path.relpath(path, self.path).replace(os.sep, '/')


# --------------------------------------------------------------------------- line files

class Entry:
    def __init__(self, stem, note='', kind='installment', label=None, line_no=0):
        self.stem = stem
        self.note = note
        self.kind = kind           # installment, extra, companion, prologue, alternate, outtake
        self.label = label         # extra text for alternates and outtakes
        self.start = None          # (keyword, text) or None
        self.end = None            # ('up to' | 'up to and including', text) or None
        self.rest_alternate = False
        self.line_no = line_no
        self.parse_note()

    def parse_note(self):
        n = self.note
        m = re.search(r'\bfrom\s+"([^"]+)"', n)
        if m:
            self.start = m.group(1)
        m = re.search(r'\bup to and including\s+"([^"]+)"', n)
        if m:
            self.end = ('incl', m.group(1))
        else:
            m = re.search(r'\bup to(?:,? not including,?)?(?: the paragraph with)?\s+"([^"]+)"', n)
            if m:
                self.end = ('excl', m.group(1))
        if 'the rest is an alternate' in n:
            self.rest_alternate = True
        if self.kind == 'installment':
            low = n.lower()
            if low.startswith('extra') or 'extra ·' in low:
                self.kind = 'extra'
            elif low.startswith('companion'):
                self.kind = 'companion'

    @property
    def borrowed(self):
        return bool(re.search(r'\bfrom the [\w-]+ line\b', self.note)) or self.kind == 'prologue'


class Group:
    """A part (bold paragraph) or a section (### heading) inside a book."""

    def __init__(self, title, level_kind):
        self.title = title
        self.kind = level_kind     # 'part' or 'section'
        self.changes = ''
        self.previously = ''
        self.entries = []
        self.alternates = []


class Book:
    def __init__(self, line, title):
        self.line = line
        self.title = title
        self.groups = [Group(None, 'part')]   # first group: entries before any heading
        self.alternates = []
        self.outtakes = []
        self.previously = ''

    def all_entries(self):
        for g in self.groups:
            for e in g.entries:
                yield e
            for e in g.alternates:
                yield e
        for e in self.alternates + self.outtakes:
            yield e

    @property
    def has_groups(self):
        return any(g.title for g in self.groups if g.entries or g.kind == 'section')


class Line:
    def __init__(self, folder, path):
        self.folder = folder
        self.path = path
        self.text = read_text(path)
        self.fm, body = split_front_matter(self.text)
        self.name = self.fm.get('line') or os.path.basename(path)[8:-3]
        self.sections = self._sections(body)
        self.problems = []
        self.books = []
        self.listed = []           # (stem, borrowed) for the checker
        self._parse()

    @staticmethod
    def _sections(body):
        out, cur = {}, None
        for line in body.split('\n'):
            m = re.match(r'^## (.+?)\s*$', line)
            if m:
                cur = m.group(1).strip()
                out[cur] = []
            elif cur:
                out[cur].append(line)
        return {k: '\n'.join(v).strip() for k, v in out.items()}

    def previously(self):
        for k, v in self.sections.items():
            if k.lower().startswith('previously'):
                return v
        return ''

    def title_fallback(self):
        t = self.fm.get('title') or self.name
        return t

    def _book_title(self, given=None):
        if given:
            return given
        bt = self.fm.get('book_title', '')
        if bt and not bt.startswith('('):
            return bt
        return self.title_fallback()

    def _parse(self):
        ro = self.sections.get('Reading order', '')
        paras = re.split(r'\n\s*\n', ro)
        book = None
        group = None
        lead_in = ''               # the last prose paragraph before a bulleted list
        multi = bool(re.search(r'^### Book \d+', ro, re.M))
        if not multi:
            book = Book(self, self._book_title())
            self.books.append(book)
            group = book.groups[0]

        for para in paras:
            p = para.strip()
            if not p or (book is None and not p.startswith('### Book')):
                continue
            first = p.split('\n')[0]

            m = re.match(r'^### Book \d+:\s*(.+)$', first)
            if m:
                rest = m.group(1).strip()
                t = re.match(r'^\*([^*]+)\*', rest)
                book = Book(self, t.group(1).strip() if t else re.sub(r'\s*\(.*\)$', '', rest))
                self.books.append(book)
                group = book.groups[0]
                lead_in = ''
                continue

            if first.startswith('### '):
                title = first[4:].strip()
                group = Group(title, 'section')
                book.groups.append(group)
                lead_in = ''
                continue

            if p.startswith('*What changes:*'):
                group.changes = p[len('*What changes:*'):].strip()
                continue
            if p.startswith('*Previously:*'):
                text = p[len('*Previously:*'):].strip()
                if group.title is None:          # straight under "### Book N": the book's own
                    book.previously = text
                else:
                    group.previously = text
                continue

            bm = re.match(r'^\*\*([^*]+)\*\*(.*)$', first)
            if bm and '\n' not in p and not re.match(r'^\d+\.', p):
                label = bm.group(1).strip()
                if not (label.endswith(':') or re.match(r'(Not in|Open question|To check)', label)):
                    group = Group(label, 'part')
                    book.groups.append(group)
                    lead_in = ''
                    continue

            if p.startswith('Prologue'):
                stem = self._find_stem_in(p)
                if stem:
                    e = Entry(stem, p, kind='prologue')
                    group.entries.append(e)
                    self.listed.append((stem, True))
                    continue

            lines = p.split('\n')
            if all(re.match(r'^\d+\.\s', l) or not l.strip() for l in lines):
                for l in lines:
                    m = re.match(r'^\d+\.\s+(.+?)(\s+\*\((.*)\)\*)?\s*$', l)
                    if not m:
                        continue
                    stem, note = m.group(1).strip(), (m.group(3) or '')
                    if stem not in self.folder.stems:
                        self.problems.append(f'reading order names "{stem}", which isn\'t a file')
                        continue
                    e = Entry(stem, note)
                    group.entries.append(e)
                    self.listed.append((stem, e.borrowed))
                continue

            if all(l.startswith('- ') or not l.strip() for l in lines):
                for l in lines:
                    m = re.match(r'^-\s+([^:*]+?):\s+\*([^*]+)\*,?\s*(.*)$', l)
                    if not m or m.group(1).strip() not in self.folder.stems:
                        continue
                    stem, what, rest = m.group(1).strip(), m.group(2).lower(), m.group(3).strip()
                    self.listed.append((stem, False))
                    if book is None:
                        continue
                    if what.startswith('alternate'):
                        e = Entry(stem, '', kind='alternate', label=rest)
                        (group.alternates if group.kind == 'section' else book.alternates).append(e)
                    elif what.startswith('retired') and 'outtake' in lead_in.lower():
                        book.outtakes.append(Entry(stem, '', kind='outtake', label=rest))
                continue

            lead_in = p

        # The line's own "Previously" opens a one-book line. In a multi-book line it is
        # used only where a book or section says so ("the line's 'Previously', above").
        prev = self.previously()
        for b in self.books:
            if not multi:
                b.previously = prev
            elif 'above' in b.previously and len(b.previously) < 80:
                b.previously = prev
            for g in b.groups:
                if 'above' in g.previously and len(g.previously) < 80:
                    g.previously = prev
            for g in b.groups:
                for e in g.entries:
                    if e.rest_alternate:
                        alt = Entry(e.stem, '', kind='alternate',
                                    label='the rest of the installment, from the point where the line diverges')
                        alt.start_after = e.end[1] if e.end else None
                        b.alternates.append(alt)

    def _find_stem_in(self, text):
        best = None
        for stem in self.folder.stems:
            if stem in text and (best is None or len(stem) > len(best)):
                best = stem
        return best


def substantive(text):
    t = (text or '').strip()
    if not t:
        return False
    low = t.lower().lstrip('*_( ')
    return not (low.startswith('none') or low.startswith('to write') or low.startswith('see each')
                or low.startswith('the same as'))


# --------------------------------------------------------------------------- checking

def check(folders, lines):
    problems = []
    for ln in lines:
        for p in ln.problems:
            problems.append(f'{ln.folder.rel(ln.path)}: {p}')
    for f in folders:
        owner = {}
        for ln in [l for l in lines if l.folder is f]:
            for stem, borrowed in ln.listed:
                if borrowed:
                    continue
                if stem in owner and owner[stem] != ln.path:
                    problems.append(f'{f.name}: "{stem}" is listed in {f.rel(owner[stem])} and {f.rel(ln.path)}')
                owner.setdefault(stem, ln.path)
        for stem, paths in sorted(f.stems.items()):
            if len(paths) > 1:
                problems.append(f'{f.name}: two files are called "{stem}"')
            if stem not in owner:
                problems.append(f'{f.name}: {f.rel(paths[0])} is in no line file')
    return problems


# --------------------------------------------------------------------------- text

def paragraphs(body):
    return re.split(r'\n[ \t]*\n', body)


def para_matches(para, target):
    p = para.strip()
    if target.startswith('#'):
        return p.split('\n')[0].strip() == target.strip()
    flat = ' '.join(p.split())
    return ' '.join(target.split()) in flat


def cut(body, start=None, end=None, start_after=None):
    """Apply a reading-order range to a file body. Returns (text, problems)."""
    ps = paragraphs(body)
    problems = []
    i0, i1 = 0, len(ps)
    if start:
        hits = [i for i, p in enumerate(ps) if para_matches(p, start)]
        if hits:
            i0 = hits[0]
        else:
            problems.append(f'"{start}" not found')
    if start_after:
        hits = [i for i, p in enumerate(ps) if para_matches(p, start_after)]
        if hits:
            i0 = hits[0] + 1
        else:
            problems.append(f'"{start_after}" not found')
    if end:
        mode, text = end
        hits = [i for i, p in enumerate(ps) if i >= i0 and para_matches(p, text)]
        if hits:
            i1 = hits[0] + (1 if mode == 'incl' else 0)
        else:
            problems.append(f'"{text}" not found')
    return '\n\n'.join(ps[i0:i1]), problems


BYLINE = re.compile(r'^[A-Z][a-z]{2} \d{1,2}, \d{4} · @\S+\s*$')
BREAK = re.compile(r'^\s*(-{3,}|\*\s*\*\s*\*[\s*]*|_{3,})\s*$')


def clean_body(body, drop_title):
    """Strip the file's own title, the export byline and make headings and breaks safe."""
    lines = body.split('\n')
    out = []
    dropped_title = not drop_title
    for i, line in enumerate(lines):
        s = line.strip()
        if not dropped_title and s:
            if s.startswith('# '):
                dropped_title = True
                continue
            dropped_title = True
        if BYLINE.match(s):
            continue
        if BREAK.match(line):
            out += ['', '::: break', '\\* \\* \\*', ':::', '']
            continue
        m = re.match(r'^(#{1,6})\s+(.*?)\s*#*\s*$', line)
        if m:
            out += ['', '::: sec', m.group(2), ':::', '']
            continue
        out.append(line)
    if not is_hard_wrapped(out):
        out = keep_line_breaks(out)
    text = '\n'.join(out)
    return re.sub(r'\n{3,}', '\n\n', text).strip() + '\n'


# A line of ordinary text (optionally quoted), not a list item, table row, div or heading.
PLAIN = re.compile(r'^(>\s*)?(?![-+*]\s|\d+[.)]\s|\||:::|#|\s*$)')


def is_text(line):
    inner = re.sub(r'^>\s?', '', line)
    return bool(inner.strip()) and bool(PLAIN.match(inner))


def is_hard_wrapped(lines):
    """True if the file wraps its prose at a fixed width (lines of 70-110 characters running on)."""
    runs = sum(1 for a, b in zip(lines, lines[1:])
               if 70 <= len(a) <= 110 and is_text(a) and is_text(b))
    return runs >= 10


def keep_line_breaks(lines):
    """In a file that isn't hard-wrapped, a single line break is meant (an address, a
    sign-off, verse). Keep it, rather than let markdown run the lines together."""
    out = []
    for a, b in zip(lines, lines[1:] + ['']):
        if (is_text(a) and is_text(b) and not a.rstrip().endswith('\\')
                and a.startswith('>') == b.startswith('>')):
            a = a.rstrip() + '\\'
        out.append(a)
    return out


def word_count(text):
    return len(re.findall(r"[A-Za-z0-9’']+", text))


def chapter_number(stem):
    m = re.match(r'^(x?\d+[A-Za-z0-9]*)[-_ ]', stem)
    return m.group(1) if m else None


def stem_title(stem):
    s = re.sub(r'^x?\d+[A-Za-z0-9]*[-_ ]', '', stem)
    s = re.sub(r'-[a-h]$', '', s)
    s = re.sub(r'^(EXTRA|SS-EXTRA|AUAU|NH|SPILS)-', '', s)
    s = s.replace('_', ' ').replace('-', ' ')
    s = re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', s)
    return s.strip()


def esc(text):
    return text.replace('[', '\\[').replace(']', '\\]')


# --------------------------------------------------------------------------- assembling

class Assembler:
    def __init__(self, book):
        self.book = book
        self.folder = book.line.folder
        self.problems = []
        self.words = 0
        self.sources = set()
        self.n = 0

    def chapter_info(self, e):
        path = self.folder.file(e.stem)
        self.sources.add(path)
        fm, body = split_front_matter(read_text(path))
        title = fm.get('title', '').strip().strip('"')
        h1 = re.search(r'^# (.+)$', body, re.M)
        has_h1 = bool(h1 and not body[:h1.start()].strip())
        if not title:
            title = h1.group(1).strip() if has_h1 else stem_title(e.stem)
        return title, body, has_h1

    def build(self):
        b = self.book
        # Plan the book first, so that extras know where the next installment is.
        # Each entry: (kind, payload, inside) where inside says whether it sits under a
        # part, section, Alternates or Outtakes heading (and so one level down).
        plan = []
        if substantive(b.previously):
            plan.append(('intro', ('Previously', '', b.previously), False))
        for g in b.groups:
            titled = bool(g.title) and (bool(g.entries) or g.kind == 'section')
            if titled:
                plan.append(('intro', (g.title, g.changes, g.previously), False))
            for e in g.entries + g.alternates:
                plan.append(('entry', e, titled))
        if b.alternates:
            plan.append(('intro', ('Alternates', '', ''), False))
            plan += [('entry', e, True) for e in b.alternates]
        if b.outtakes:
            plan.append(('intro', ('Outtakes', '', 'Retired drafts, kept for comparison.'), False))
            plan += [('entry', e, True) for e in b.outtakes]

        # Heading levels: parts and sections 1; installments 1, or 2 inside a part;
        # an extra one level below the installment it follows.
        levels = {}
        last_inst_level = None
        for i, (kind, x, inside) in enumerate(plan):
            if kind == 'intro':
                levels[i] = 1
                last_inst_level = None
                continue
            base = 2 if inside else 1
            if x.kind == 'extra' and last_inst_level is not None:
                levels[i] = last_inst_level + 1
            else:
                levels[i] = base
                if x.kind != 'extra':
                    last_inst_level = base
        deepest = max(levels.values()) if levels else 1
        self.levels = (1, 1, deepest)

        infos, seen_titles, seen_stems = {}, {}, {}
        for i, (kind, x, _) in enumerate(plan):
            if kind == 'entry':
                title, body, has_h1 = self.chapter_info(x)
                infos[i] = (title, body, has_h1)
                seen_titles.setdefault(title.lower(), set()).add(x.stem)
        repeated = {s for s in (x.stem for k, x, _ in plan if k == 'entry')
                    if sum(1 for k, y, _ in plan if k == 'entry' and y.stem == s) > 1}

        out = []
        prev_installment = None
        for i, (kind, x, _) in enumerate(plan):
            anchor = f'c{i:03d}'
            if kind == 'intro':
                title, changes, prev = x
                out.append(f'{"#" * levels[i]} {esc(title)} {{#{anchor}}}\n')
                bits = []
                if changes:
                    bits.append(f'*What changes:* {changes}')
                if substantive(prev):
                    bits.append(prev if title == 'Previously' else f'*Previously:* {prev}')
                if bits:
                    out.append('::: intro\n' + '\n\n'.join(bits) + '\n:::\n')
                prev_installment = None
                continue

            e = x
            title, body, has_h1 = infos[i]
            num = chapter_number(e.stem)
            shown = title
            if num and not e.stem.startswith('x') and not shown.startswith(num):
                if len(seen_titles[title.lower()]) > 1 or num[0].isdigit():
                    shown = f'{num} · {title}'
            if e.stem in repeated:
                sec = re.search(r'§[IVXLC]+(?:–[IVXLC]+)?', e.note)
                if sec:
                    shown += f' ({sec.group(0)})'
                elif seen_stems.get(e.stem):
                    shown += ' (continued)'
                elif getattr(e, 'start_after', None):
                    shown += ' (the rest)'
            seen_stems[e.stem] = seen_stems.get(e.stem, 0) + 1

            text, probs = cut(body, e.start, e.end, getattr(e, 'start_after', None))
            for p in probs:
                self.problems.append(f'{e.stem}: {p}')
            text = clean_body(text, drop_title=has_h1 and not e.start)
            self.words += word_count(text)

            cls = {'extra': '.extra', 'alternate': '.alternate', 'outtake': '.outtake'}.get(e.kind, '')
            out.append(f'{"#" * levels[i]} {esc(shown)} {{#{anchor} {cls}}}\n')
            label = self.label(e, plan, i, prev_installment)
            if label:
                out.append('::: label\n' + label + '\n:::\n')
            out.append(text)
            if e.kind != 'extra':
                prev_installment = (e, title)
        return '\n'.join(out)

    @staticmethod
    def tidy(text):
        """Drop bookkeeping from a line-file note before it's shown in the book."""
        t = re.sub(r'\s*\((?:C|Line Map)[^()]*\)', '', text)
        t = re.sub(r'\s*Goes in an? "?Alternates"? section[^.]*\.?', '', t)
        return t.strip().rstrip('.,;:')

    def label(self, e, plan, i, prev):
        if e.kind == 'extra':
            n = e.note
            m = re.search(r'continues\s+("[^"]+"|“[^”]+”)', n)
            if m:
                what = f'Extra · continues {m.group(1)}'
            elif 'continuation' in n:
                what = 'Extra · continuation'
            else:
                m = re.match(r'^EXTRA-(\d+[A-Za-z0-9]*)', e.stem)
                if m:
                    what = f'Extra · side piece to {m.group(1).lstrip("0") or "0"}'
                elif prev:
                    pnum = chapter_number(prev[0].stem)
                    what = f'Extra · side piece to {pnum or "“" + prev[1] + "”"}'
                else:
                    what = 'Extra · side piece'
            for j in range(i + 1, len(plan)):
                kind, x, _ = plan[j]
                if kind == 'intro':
                    return f'{what} · [Skip to “{x[0]}” →](#c{j:03d})'
                if x.kind != 'extra':
                    return f'{what} · [Skip to the next installment →](#c{j:03d})'
            return what
        if e.kind == 'alternate':
            lab = self.tidy(e.label or '')
            return 'Alternate' + (f' · {lab}' if lab else '')
        if e.kind == 'outtake':
            lab = self.tidy(e.label or '')
            return 'Outtake' + (f' · {lab}' if lab else '')
        if e.kind == 'companion':
            return 'Companion piece'
        if e.kind == 'prologue':
            m = re.search(r'up to and including\s+"([^"]+)"', e.note)
            return 'Prologue · the opening of this installment' + (f', up to “{m.group(1)}”' if m else '')
        if e.borrowed:
            m = re.search(r'\bfrom the ([\w-]+) line\b', e.note)
            lab = f'From the {m.group(1)} line'
            if e.end:
                lab += f', up to the point where this book takes over'
            return lab
        return None


# --------------------------------------------------------------------------- building

def find_pandoc():
    p = shutil.which('pandoc')
    if p:
        return p
    guess = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Pandoc', 'pandoc.exe')
    return guess if os.path.exists(guess) else None


def safe_name(title):
    s = title.replace(':', ' -').replace('/', ' - ').replace('*', '')
    s = re.sub(r'[\\?"<>|]+', '-', s).strip(' .-')
    return re.sub(r'\s+', ' ', s)


def digest(parts):
    h = hashlib.sha256()
    for p in parts:
        h.update(p if isinstance(p, bytes) else p.encode('utf-8'))
        h.update(b'\0')
    return h.hexdigest()


def build_book(book, md, out_path, pandoc, levels):
    ident = 'urn:uuid:' + str(uuid.uuid5(uuid.NAMESPACE_URL, 'claude-fic/' + book.line.name + '/' + book.title))
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, 'book.md')
        with open(src, 'w', encoding='utf-8') as fh:
            fh.write(md)
        cmd = [pandoc, src, '-f', 'markdown-yaml_metadata_block-implicit_figures-auto_identifiers',
               '-t', 'epub3', '-o', out_path, '--toc', f'--toc-depth={levels[2]}',
               f'--split-level={levels[2]}', '--css', CSS,
               '--metadata', f'title={book.title}', '--metadata', f'author={AUTHOR}',
               '--metadata', f'lang={LANG}', '--metadata', f'identifier={ident}']
        r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
        if r.returncode != 0:
            raise RuntimeError(r.stderr.strip())
        return r.stderr.strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('folders', nargs='*', help='source folders (default: Modern AU and Waves-From-TSE)')
    ap.add_argument('--line', action='append', help='only build this line (its `line:` value); repeatable')
    ap.add_argument('--out', default=ROOT, help='where the EPUBs go (default: ToTheWavesMyHeartIsWed/)')
    ap.add_argument('--force', action='store_true', help='rebuild even if nothing changed')
    ap.add_argument('--check', action='store_true', help='check the line files and stop')
    ap.add_argument('--list', action='store_true', help='list the books and word counts without building')
    ap.add_argument('--keep-md', action='store_true', help='also write each book\'s assembled markdown next to it')
    args = ap.parse_args()

    names = args.folders or DEFAULT_FOLDERS
    folders = []
    for n in names:
        p = n if os.path.isabs(n) else os.path.join(ROOT, n)
        if not os.path.isdir(p):
            sys.exit(f'No such folder: {p}')
        folders.append(Folder(p))
    lines = [Line(f, lf) for f in folders for lf in sorted(f.line_files)]

    problems = check(folders, lines)
    print(f'{sum(len(f.stems) for f in folders)} files, {len(lines)} line files, '
          f'{sum(len(l.books) for l in lines)} books.')
    if problems:
        print(f'{len(problems)} problem(s) in the line files:')
        for p in problems:
            print('  ' + p)
    else:
        print('Line files: no problems.')
    if args.check:
        sys.exit(1 if problems else 0)

    pandoc = None if args.list else find_pandoc()
    if not args.list and not pandoc:
        sys.exit('pandoc not found. Install it from https://pandoc.org/ or put it on the PATH.')

    os.makedirs(args.out, exist_ok=True)
    state_path = os.path.join(args.out, STATE_FILE)
    try:
        state = json.load(open(state_path, encoding='utf-8'))
    except (OSError, ValueError):
        state = {}
    tool_hash = digest([read_text(__file__), read_text(CSS)])

    built = skipped = failed = 0
    names_used = {}
    for ln in lines:
        if args.line and ln.name not in args.line:
            continue
        for book in ln.books:
            asm = Assembler(book)
            md = asm.build()
            fname = safe_name(book.title) + '.epub'
            if fname in names_used:
                fname = safe_name(f'{book.title} ({ln.name})') + '.epub'
            names_used[fname] = True
            out_path = os.path.join(args.out, fname)
            flag = '  ** over the Kindle limit **' if asm.words > WORD_LIMIT else ''
            where = f'{ln.folder.name} / {ln.name}'
            print(f'{asm.words:8,} words  {fname}  [{where}]{flag}')
            for p in asm.problems:
                print(f'          problem: {p}')
            if args.list:
                continue
            h = digest([tool_hash, md])
            if not args.force and state.get(fname) == h and os.path.exists(out_path):
                skipped += 1
                continue
            try:
                warn = build_book(book, md, out_path, pandoc, asm.levels)
                if args.keep_md:
                    with open(out_path[:-5] + '.md', 'w', encoding='utf-8') as fh:
                        fh.write(md)
                state[fname] = h
                built += 1
                if warn:
                    print('          pandoc: ' + warn.replace('\n', '\n          pandoc: '))
            except RuntimeError as err:
                failed += 1
                print(f'          FAILED: {err}')
    if not args.list and not args.line and not args.folders:
        # A full run: remove books this script built before that no longer exist
        # (a line was split, or a book renamed).
        for old in sorted(set(state) - set(names_used)):
            path = os.path.join(args.out, old)
            if os.path.exists(path):
                os.remove(path)
                print(f'Removed {old} (no longer a book)')
            del state[old]
    if not args.list:
        with open(state_path, 'w', encoding='utf-8') as fh:
            json.dump(state, fh, indent=1, sort_keys=True)
        print(f'Built {built}, unchanged {skipped}, failed {failed}. EPUBs are in {args.out}')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
