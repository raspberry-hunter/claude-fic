# Modern AU

C's modern AU fiction, moved out of the Martin-modern-AU Project on claude.ai in December 2026.

- **`00-Line Map.md`**: every line and every file, where each line branches, and what's still to decide.
- **One folder per line.** Each has a `00-Line` file (where the line comes from, a "Previously" note, the reading order) and a `00-Rulings` file (C's rulings for that line).
- **`reference/`**: the Series Bible, the Writing Rules, the NCI Series Plan and the EOC Handoff.
- **`tools/`**: `file-manifest.csv` (which folder, line and kind every Project doc belongs to), `import_project_docs.py` (copies the docs in from a claude.ai data export) and `check_files.ps1` (checks front matter, line files and the Line Map; run `powershell -ExecutionPolicy Bypass -File "tools\check_files.ps1"`). The EPUB build script will go here too.
- **`CLAUDE.md`**: instructions for Claude Code.

## Where the text came from

On 8 December 2026 all 215 Project docs were downloaded from the Project's own docs list on claude.ai (in the built-in browser, signed in as C) as `martin-modern-au-docs.json`, with a SHA-256 checksum for each doc. Every checksum was verified, and `tools/import_project_docs.py` placed the 211 modern-AU files here. Each file is byte for byte what was in the Project, except that `line:` and `kind:` were added to its front matter. The three period docs in the Project were left out.

To re-import (for example, after more work is done in the Project): download a fresh copy the same way, then run `python3 tools/import_project_docs.py <file> --dry-run`, check the report, and run it again with `--force` to overwrite. Note that `--force` replaces each file with the Project copy, so it would undo any edits made here since (such as the 9 December status cleanup); check `git diff` afterwards. Python isn't installed on this machine at the moment.

## Building EPUBs

The build script is shared with `../Waves-From-TSE/` and lives one level up, in `../tools/build_epubs.py`. From `ToTheWavesMyHeartIsWed/`:

```
py -3 tools/build_epubs.py
```

It reads every line file's reading order, checks that each file is listed exactly once, and builds one EPUB per book (several for a line split into `### Book N:` sections) into `ToTheWavesMyHeartIsWed/`, where `.gitignore` keeps them out of git. Only books whose text has changed are rebuilt; `--force` rebuilds all, `--list` shows the books and word counts, `--line e` builds one line. The conventions it reads are in `../Waves-From-TSE/00-Line Map.md` §3.
