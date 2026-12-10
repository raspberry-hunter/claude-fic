# Modern AU — instructions for Claude Code

This folder holds C's modern AU fiction: the main line (No Competing Interests, Expression of Concern, Correspondence), its branches and variants, and two related series (Active Comparator and Inception Cohort). It sits inside C's Git-synced Obsidian vault. Read `00-Line Map.md` first: it lists every line and file, the folder structure, and the open decisions.

## How C wants to work

- **Push back.** If C asks for something that doesn't make sense, or there's a better way, say so. Nearly everything she proposes is tentative. Say so, too, when her idea is good. If she says "authorial fiat" (or "do what I asked after all"), do what she asked.
- **Internal consistency to the modern story beats the bibles.** The period bibles (in C's other project) are a source of parallels, not canon.
- **Plans change.** If a new installment makes a later plan stop making sense, change the plan. For big changes, discuss first.
- **Discuss, then write.** A discussed idea isn't a commission. "Not yet" means don't draft it. Some ideas are for chat only (see the rulings files).
- **Judgement calls on structure** (how to split EPUBs, ordering, titles): propose, then wait for C's approval before building.

## What C likes in her fiction

Intense people, and taking things and people apart to see what makes them work and not work; for this cast that usually means being braked. Consent matters a great deal to her. She likes putting characters back together working better, and rarely wants the terrible story. Once she has spent time in a character's POV she wants them to be okay. She thinks she's often a little too soft on Reggie because he's the main POV character, so watch for that. She almost always wants humour, mostly the characters' own, running alongside real feeling.

## Order of authority

1. C's rulings: `<line folder>/00-Rulings <line>.md`.
2. The installment text.
3. `reference/00-Modern AU Series Bible.md` and `reference/00-Modern AU Writing Rules.md`.
4. `00-Line Map.md` and the `00-Line` files.

Where a lower source disagrees with a higher one, fix the lower one.

## Conventions

- **File names** and **front matter**: Series Bible §1, and Line Map §3.2 for EXTRAs. Every fiction file has `title`, `series`, `order`, `status`, `placement`, `summary`, `line` and `kind`.
- **`kind`**: `installment`, `side` (an EXTRA: missing scene or companion piece), `continuation` (part 2 of a side piece), `alternate` (a second take on something that exists; give `alternate_of`), `retired` (`x` files).
- **New files**: a continuation gets a number (`EXTRA-31-0-2`), an alternate says so (`EXTRA-31-1-alt`). Letters after a number are reserved for lines.
- **`status`**: `claude-draft`, `my-draft` (C wrote it) or `collaboration-draft`. Nothing else in that field.
- **Writing**: follow `reference/00-Modern AU Writing Rules.md`. British English. Blank lines between list items, letter sign-offs and other line-by-line text (single line breaks run together on C's screen). Give a word count with every delivered file. Don't summarise fiction you've written back to C; tell her only what she should know that isn't in the text, and list any inventions she didn't discuss.

## When you add or change an installment

In the same commit:
- the installment itself;
- the line's `00-Line` file (reading order, and "last written" in its front matter);
- the line's `00-Rulings` file, with any rulings C gave (dated, in her words where possible; mark a replaced ruling as superseded rather than deleting it);
- `00-Line Map.md`, if a file or line was added.

Revise surgically: change what C named, say exactly what changed. Keep superseded drafts in git history, not as `x` copies, unless C asks for a comparison copy.

## Git

This folder shares a repository with the rest of C's vault. **Only stage and commit files inside this folder.** Commit per installment or per revision, with a message that says which file and what changed. Built EPUBs don't go into git (see `.gitignore`).
