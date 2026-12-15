---
title: Line map
status: claude-draft
placement: Reference document, not fiction. Written 9 December 2026, when this folder (once `PreviousFic`) was merged with the Waves zip and sorted. Replaces the Waves Project's line map and the working notes kept while sorting.
summary: Every line in Waves-From-TSE, where it comes from, which folder and line file it lives in, how long it is, what's settled, what's still open, and the line-file conventions the EPUB build reads.
---

# Waves-From-TSE: line map

## 0. What this is

This folder holds all of C's period fic descended from *To the Waves My Heart Is Wed*: the TSE/TCI canon and its many branches, the Shore Establishment Trilogy, the Serial Sampling world and Signal and Noise. C's original *Waves* (chapters 1–9) isn't here: it isn't Claude fic. The modern AU is in `../Modern AU/`.

Each line has a **line file** (`00-Line <name>.md`) at the top of its folder. The line file is the manifest for that line's book: its reading order is what the EPUB build reads. This map is the overview; the line files are the detail. **When you add or change a file, update its line file, and this map if a line is added.**

**Authority:** C's rulings (none are written down for these lines yet), then the installment text, then `reference/` (the Series Bible, Relationships, the Writing Rules), then the line files, then this map.

**Checked:** on 9 December 2026 all 377 fiction and note files (outside `reference/`) were listed in exactly one line file, either in a reading order or as not in the book.

## 1. The tree

```
C's original: To the Waves My Heart Is Wed, chapters 1–9 (not in this folder)
│
├── TSE 01–07 (shared trunk)
│   ├── TSE 08–09 → TCI 01–25
│   │   ├── DFL 01–03 (spin-off after TCI 24)
│   │   └── TNR 01–20 (forks at TCI 15, the 1946 corridor)
│   │       ├── DFLN (DFL in the TNR world; replaces DFL 03 on)
│   │       ├── TFL 01–12 (April 1963, in place of TNR 19)
│   │       ├── AER 01 + forks 01b–01f (1964, in place of TNR 19)
│   │       └── ACR 01 (February 1957, in place of TNR 13 on)
│   │           ├── a 02–07: Frank chooses
│   │           └── b 02b–08b: the bleak line
│   │               ├── e (inside 03b; no Marguerite)
│   │               ├── c (inside 05b)
│   │               ├── i (after 05b)
│   │               │   ├── j (after 07i) ── k (j's history + Jean's secret) ── FF
│   │               │   └── m (after 07i)
│   │               └── d (inside 07b)
│   │                   ├── f, seven takes (no Marguerite)
│   │                   ├── g (Pearl's g2 ending; g1 retired)
│   │                   └── h
│   └── Trilogy TSE 08–10 → ASA 01–12 → NFT 01–13
│       └── divergence AUs (the 1946 corridor; and after NFT 13)
│
├── Waves Part 2, chapters 10–18
│   └── Serial Sampling (AU-7) 01–13
│       ├── prequel: Case Series → Depreciation → Intake (1946–54)
│       │   └── Spilsbury AU (from the January 1947 costing)
│       ├── Natural History 01–07 (1957–88)
│       │   └── Discontinuation (the 1966 San Juan decision): base, Variant B, Variant C
│       └── Item Four (its own story, 1954–86)
│
└── Signal and Noise (standalone AU, from the night of 19 May 1954)
```

There is no ACR l line: the letters run k, then m.

## 2. Every line

Folders are relative to `Waves-From-TSE/`. **ARV** is `TheCommonInterestDuology/Reggie-Spilsbury-TNR/Post-Reggie-Spilsbury/AccountRenderedVariants/`; **RST** is `TheCommonInterestDuology/Reggie-Spilsbury-TNR/`; **SSNH** is `SerialSamplingNaturalHistory/`. Word counts are for the reading order only (no alternates or retired drafts), as of 9 December 2026.

### 2.1 The TSE / TCI world

| Line | Book title | Folder | Files | Words | Notes |
|---|---|---|---|---|---|
| tse | *The Shore Establishment* | `TheCommonInterestDuology/A-TSE/` | 9 | 37,377 | 01–07 shared with tse-t |
| tci | *The Common Interest* | `TheCommonInterestDuology/B-TCI/` | 25 | 91,692 | |
| dfl | *Drawn from Life* | `RST/DrawnFromLife/` | 3 | 11,640 | |
| dfln | (to decide) | `RST/DrawnFromLife/` | 10 | 35,131 | opens with DFL 01–02, borrowed |
| tnr | *The Next Room* | `RST/TNR-Original/` | 20 | 92,164 | |
| tfl | *The Fourth Leaf* | `RST/TFL-TheFourthLeaf/` | 13 | 38,431 | reads 01 up to half past midnight, then 01b |
| aer | *An Excellent Reason* | `RST/Reggie-Spilsbury-whump/` | 6 | 42,865 | trunk and five forks |
| acr-a | (to decide) | `ARV/a-AccountRendered/` | 7 | 30,045 | 01 is the trunk of every ACR line |
| acr-b | (to decide) | `ARV/b-Bleak/` | 7 | 39,322 | |
| acr-c | (to decide) | `ARV/c-terminal-reunion/` | 3 | 23,954 | |
| acr-d | (to decide) | `ARV/d-Alec-death-Reggie-healing/` | 2 | 12,301 | |
| acr-e | (to decide) | `ARV/e-Alec-lives-Reggie-Pascual/` | 6 | 35,836 | |
| acr-f | (to decide) | `ARV/f-Alec-dies-Reggie-Pascual/` | 13 | 83,148 | seven takes |
| acr-g | (to decide) | `ARV/g-Win-Tillerman/` | 16 | 152,223 | two books: to Reggie's death (19g2), then 24g and Marcia's 21g–23g; g1 (18g) retired |
| acr-h | (to decide) | `ARV/h-Clement/` | 6 | 70,254 | |
| acr-i | (to decide) | `ARV/i-Alec-lives-Reggie-healing/` | 15 | 138,651 | |
| acr-j | (to decide) | `ARV/j-Frances/` | 36 | 286,669 | two books: 08j–21j, then the rest; 22 installments, 14 side pieces |
| acr-k | (to decide) | `ARV/k-Charles/` | 16 | 165,904 | two books: 01k–09k and the k ending, then the other endings, *Part 2: Terminal Events* |
| acr-m | (to decide) | `ARV/m-Marilyn/` | 8 | 84,051 | |
| ff | *Fellow Feeling* | `RST/Post-Reggie-Spilsbury/FF-FellowFeeling/` | 16 | 139,517 | |

### 2.2 The Shore Establishment Trilogy

| Line | Book title | Folder | Files | Words | Notes |
|---|---|---|---|---|---|
| tse-t | *The Shore Establishment* (Trilogy) | `TheShoreEstablishmentTrilogy/A-TSE/` | 10 | 38,926 | 01–07 borrowed from tse; own 08–10 |
| asa | *A Standing Arrangement* | `TheShoreEstablishmentTrilogy/B-ASA/` | 12 | 60,221 | |
| nft | *Not Fewer Than Two* | `TheShoreEstablishmentTrilogy/C-NFT/` | 13 | 68,713 | |
| tse-au | (to decide) | `TheShoreEstablishmentTrilogy/various-death-scenarios-AU/` | 5 | 37,722 | four sections |

### 2.3 Waves Part 2 and the Serial Sampling world

| Line | Book title | Folder | Files | Words | Notes |
|---|---|---|---|---|---|
| waves-2 | (to decide) | `ToTheWavesMyHeartIsWed_Part2/` | 11 | 54,554 | chapters 10–18, plus two side pieces about Reggie at the school, *No Observations* and *Condition of Observer* |
| ss | *Serial Sampling* | `SSNH/SerialSamplingRevC/` | 17 | 65,367 | RevC, plus four side pieces from `SerialSamplingMissingScenes/` |
| ss-prequel | (to decide) | `SSNH/C-Prequel-Salisbury/` | 4 | 18,303 | |
| ss-spilsbury | (to decide) | `SSNH/A-AU-Spilsbury-SS/` | 5 | 17,334 | borrows the opening of SS 01 |
| nh | *Natural History* | `SSNH/B-NaturalHistory/` | 8 | 42,373 | |
| disc | *Discontinuation* | `SSNH/AU-AU-Discontinuation/` | 11 | 61,634 | base, Variant B, Variant C |
| item-four | *Item Four* | `SSNH/ItemFour/` | 1 | 10,309 | |

### 2.4 Signal and Noise

| Line | Book title | Folder | Files | Words | Notes |
|---|---|---|---|---|---|
| sn | *Signal and Noise* | `SignalAndNoise/` | 4 | 43,338 | no front matter in the files |

### 2.5 Reference

`reference/` holds the Series Bible (two parts), Relationships, the Writing Rules, and Reggie's and Pascual's calibration sheets. Notes that belong to one line are listed in that line file as *reference*: the TNR handoff note (TNR), the old ACR contents page (ACR a), the Trilogy's continuity notes, forward plan, handoff and arc plan (TSE-T, ASA, NFT), the TSE 06 retcon patch (ASA), the Longform index for Serial Sampling version A (SS) and *Two variants on Section II* (Discontinuation).

## 3. Line files: the conventions the build reads

The build script is `../tools/build_epubs.py`, shared with `../Modern AU/`. From `ToTheWavesMyHeartIsWed/`, run `py -3 tools/build_epubs.py` (all books whose text has changed), `--list` (books and word counts, no building), `--check` (line files only), `--line acr-j` (one line) or `--force` (rebuild everything). Books go in `ToTheWavesMyHeartIsWed/`, kept out of git by `.gitignore`. It warns when a book is over 135,000 words, the Kindle limit Modern AU settled on.

The same format as `../Modern AU/`'s line files, with three additions (marked **new**). The build script reads both folders.

- **Front matter:** `title`, `line`, `book_title`, `branches_from`, `branch_point`, `status`.
- **Sections:** `## Where it comes from`, `## Previously` (opens the book), `## Reading order`, `## Branches off this line`.
- **Reading order:** a numbered list of file names without `.md`. A note after the name goes in `*( … )*`.
  - `*(extra · side piece …)*` or `*(extra · continuation …)*`: marked as an extra in the book and skippable.
  - `*(companion …)*`: a separate piece read in place, but not skippable.
  - A **bold paragraph** between items starts a part of the book.
  - A `### heading` starts a section (a take, fork, ending or variant). `*What changes:*` and `*Previously:*` paragraphs under it open that section.
- **New: borrowed files.** `*(from the TSE line)*` means the file belongs to another line but is read here too. It's listed, and owned, in its own line's file.
- **New: part of a file.** `*(up to "…")*` reads a file up to, not including, the paragraph or heading that starts with or contains the quoted text; `*(up to and including "…")*` keeps that paragraph; `*(from "…")*` starts there. A quoted `## X` heading matches that heading line exactly. A file may appear more than once in one reading order this way (Discontinuation splits three files so that inserts are read where they belong).
- **Not in the reading sequence:** a bulleted list, `- name: *alternate*, …`, `- name: *retired draft*, …` or `- name: *reference*, …`. Alternates go in an "Alternates" section at the end of the book (or of their section); retired drafts and reference notes are left out.
- **New: the remainder of a split file as an alternate.** Add `the rest is an alternate` to an `up to` note, and the build puts the rest of that file in the Alternates section. TFL 01 *Gross Findings* is the only case so far: read up to the divergence, then 01b.

## 4. Settled

**The folder (C, 9 December 2026)**

- Renamed from `PreviousFic`. Everything from the Waves zip moved in except C's original *Waves*.
- Where a file existed both here and in the Waves zip, this folder's copy stays. The differing files were settled one by one: for TCI 01, 04, 07, 09, 10, 11, 12, 14, 16 and 22, the copies here (continuity-consistent: 197 dies 2 April 1956; Pascual is 43; twenty-one years a vet; the government launch); for TCI 02 *Two Questions*, the Waves copy (for its dialogue); for 09f6, 09f7 and 18g, the Waves copies.
- TSE branches after 07. 01–07 are kept once, in `TheCommonInterestDuology/A-TSE/`.
- The e-line files carried old names here (`1004e`–`1008e`, and `04e`/`05e` for the retired pair). They now have the names the line file uses: `04e`–`08e`, and `x04e`/`x05e` (C's ruling of 8 December 2026 on the canonical e line).

**Waves Part 2, Signal and Noise, Item Four (C, 9 December 2026)**

- *Waves* Part 2 is in the same line as Serial Sampling (SS is its sequel) but is its own book.
- Signal and Noise is a standalone AU with the same characters.
- *Item Four* is its own story and its own book, with no variants or sequels. It moved into `SSNH/ItemFour/`.

**Serial Sampling (C, 9 December 2026)**

- RevC is canonical. Version A and RevB are retired drafts; *In Order* (A's Chapter 6 missing scene) is retired and renamed `x01-…`.
- The four missing scenes are side pieces, placed by date.
- The prequel is one book: *Case Series*, *Depreciation*, *Intake*, with *False Positive* as a side piece and *Retention* as an alternate.
- The Spilsbury AU is a separate AU line: in 1947–48 Spilsbury and Reggie have a relationship, and Reggie has a crush on Atherton, which Spilsbury uses to terrible effect. *Selection-1946-48-b*, which *Interested Party* refers to, is missing, and C doesn't know what it was.
- Three of its files had `—-` (an em dash) where `---` belonged. Fixed.

**Discontinuation (C, 9 December 2026)**

- One book: the 1966 base, then Variant B, then Variant C.
- *Two variants on Section II* is closer to rulings than fiction and isn't in a book.
- Retired: *Steady State* `-b` (keep `-d`), *Second Observer* `-e` (keep `-g`), and the stand-alone *The Fourth Week*, *D. Nairn* and *Two Years*, which are now part of *Variant C*.
- *Two Years* was merged into *Variant C* §VI: its subheadings became scene breaks; its three notes to itself were replaced by the existing paragraphs they named. The "Not to reach" line was cut: "…Reggie began to sit where he could be reached. Not to reach. But there is a chair…"
- *The Twelve-Acre* and *No Heading* stay separate, as companions read after §IX.
- *Second Observer* stays separate, between §III and §IV of *The Fourth Entry*. Both its patches were applied to *The Fourth Entry* §IV, and Ramón's earlier line now reads "…he said so on the Thursday and was told he was right."
- *The Airport Road*: Version A (*yes*) is read in sequence; Version B (*no*) was split into its own file, `-alt`, unchanged, and goes in as an alternate.

**The build (C, 9 December 2026)**

- Author: C.C. No covers. For a Kindle. Built EPUBs go at the top level of `ToTheWavesMyHeartIsWed/`, and its `.gitignore` keeps them out of git.

**Splits (C, 10 December 2026)**

- The 135,000-word limit is a guide, not a hard rule: Kindle copes because each installment is its own file inside the EPUB.
- **j:** two books. Part 1 is 08j–21j (125k); Part 2 is the Cambridge interludes, 22j–26j, the wedding, *Other eyes* and the coda (162k).
- **k:** two books. Part 1 is 01k–09k and the k ending, 10k (117k). The other endings (k2, k3, k4; 53k) are a book of their own, *Account Rendered, k line, Part 2: Terminal Events*.
- **g:** two books. Part 1 runs to Reggie's death: 09g–17g, 18g2, 20g2, 19g2 (109k). Part 2 has the other installments: 24g, then Marcia's 21g–23g (43k). The g1 ending, 18g *In Credit* (Samuel Grant), is retired as `x18g-ACR_In_Credit`: kept, but not in a book.

## 5. Still open

**For C to decide**

1. **TSE 06 and the retcon patch** (`B-ASA/PATCH-06-TSE_Negative_Result.md`): apply it to the shared 06, or give the Trilogy book its own patched copy? (TSE-T line file.)
2. **Book titles** for every line marked "(to decide)" in §2. The ACR books are called *Account Rendered, a line* and so on for now (C, 10 December 2026: ACR spelled out, with the line letter); a real title for any of them can replace that. Series titles exist for TSE, TCI, DFL, TNR, TFL, AER, FF, ASA, NFT, SS, NH, Discontinuation, Item Four and Signal and Noise.
3. **Where the k endings branch from** (k2, k3, k4 change events from 1999 on, but 07k–09k assume Reggie died in 1999). (ACR-k line file.)
4. **TNR's order:** number order, or story order (17, 18, 16, 20, 19)? (TNR line file; the Waves map leaned to number order.)
5. **DFLN:** include DFL 01–02 at the front (as now), or summarise them in the "Previously"?
6. **NH:** *The Check* (May 1987) is placed after NH-07 (March 1988), because its own note says NH-07 is the ending. Right?
7. **The Spilsbury AU** borrows SS 01 up to the paragraph its *Baseline* variant replaces. Right? And should it borrow *Case Series* up to the January 1947 costing too, rather than summarise it?
8. **Long lines:** i (142k) and FF (138k) are each one book, a little over the guide. Split them (i after 14i; FF 14–16 as a short book), or leave them whole?

**For Claude to do**

9. **"Previously" notes** marked *(To write)* in the new line files (ASA, NFT, the divergence AUs, SS, the SS prequel's AU, NH, Discontinuation, Item Four) need writing from a read of the text. The old Waves line files' notes are first drafts that C hasn't checked.
10. **Possible continuations** in j: 19jz3 (of 19jz2), and 28jx3–4 (of 28jx2). Check, and mark as `extra · continuation` if so.

**Known problems, from the Waves map, not yet fixed**

11. 13g still has "before she'd ever met Lloyd", which conflicts with the 1968 doorstep in 21g. Suggested fix: "before they were married."
12. The Series Bible part 2 has 11m2 and 11m3's titles the wrong way round.
13. Title clashes, harmless in file names, but the EPUB contents should show numbers too: *Remarks* (10f, 09f2x); *By Return* (10h, x05e); *Cleared* (11g, 08e); *Joint and Several* (13i, 06e); *Account Stated* (18i, 18ib); *Account Rendered* (19g2, and the series name); *Intake* (ASA 02, SS prequel 00c); *Correspondence* (TNR 05, ASA 09); *Replication* (divergence AU 03, SS 10); *Baseline* (16j, SS 01); *Repeated Measures* (18j, SS 05); *Steady State* (11f8, Discontinuation); *Unblinding* (19jx3, Discontinuation); and TSE 08 *Ordinary Time* and 09 *A Likeness*, which are different pieces in the TSE and Trilogy lines under the same titles.
14. The Series Bible (§0, §4, §5) overlaps this map and is out of date on coverage. It should point here for the tree and file lists.
15. Spaces or underscores in file names (TSE 01–07, TNR 01–10, Signal and Noise and others use spaces). Nothing breaks; leave unless C wants it tidy.
