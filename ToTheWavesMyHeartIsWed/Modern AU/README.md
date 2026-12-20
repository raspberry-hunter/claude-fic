# Modern AU

C's modern AU fiction, moved out of the Martin-modern-AU Project on claude.ai in December 2026.

- **`00-Line Map.md`**: every line and every file, where each line branches, and what's still to decide.
- **One folder per line.** Each has a `00-Line` file (where the line comes from, a "Previously" note, the reading order) and a `00-Rulings` file (C's rulings for that line).
- **`reference/`**: the Series Bible, the Writing Rules, the NCI Series Plan and the EOC Handoff.
- **`tools/`**: `file-manifest.csv` (which folder, line and kind every Project doc belongs to), `import_project_docs.py` (copies the docs in from a claude.ai data export) and `check_files.ps1` (checks front matter, line files and the Line Map; run `powershell -ExecutionPolicy Bypass -File "tools\check_files.ps1"`). `build_epubs.ps1` and `epub.css` build the EPUBs (see below).
- **`CLAUDE.md`**: instructions for Claude Code.

## Where the text came from

On 8 December 2026 all 215 Project docs were downloaded from the Project's own docs list on claude.ai (in the built-in browser, signed in as C) as `martin-modern-au-docs.json`, with a SHA-256 checksum for each doc. Every checksum was verified, and `tools/import_project_docs.py` placed the 211 modern-AU files here. Each file is byte for byte what was in the Project, except that `line:` and `kind:` were added to its front matter. The three period docs in the Project were left out.

To re-import (for example, after more work is done in the Project): download a fresh copy the same way, then run `python3 tools/import_project_docs.py <file> --dry-run`, check the report, and run it again with `--force` to overwrite. Note that `--force` replaces each file with the Project copy, so it would undo any edits made here since (such as the 9 December status cleanup); check `git diff` afterwards. Python isn't installed on this machine at the moment.

## Building EPUBs

`tools/build_epubs.ps1` builds one EPUB per book into `dist/` (ignored by git), using Pandoc. Each line file's reading order is the manifest; the main line and Active Comparator files say how they split into books (`### Book N: *Title*`), and every other line is one book titled by its `book_title`. The decisions behind it are in Line Map §6a.

Run from this folder:

```powershell
powershell -ExecutionPolicy Bypass -File "tools\build_epubs.ps1"
```

It rebuilds only books whose files have changed, and prints each book's word count and rough page count (it warns over 135k words, the Kindle limit). Options: `-Force` rebuilds everything; `-Book "line e"` builds only books whose title contains that text; `-List` lists the books without building; `-Author "..."` sets the author shown on the Kindle (default `C`).

Then send the `.epub` files to the Kindle with Send to Kindle.

What it does to the text: front matter is dropped; each installment and each extra starts its own file and its own contents entry (installments numbered, e.g. "14 · Double-Blind"); extras are indented under the installment they follow, titled in italics, with a label ("Extra · side piece to 22") and a skip link; section numerals and board-thread headings stay in the text but out of the contents; `---` scene breaks become a short rule.
