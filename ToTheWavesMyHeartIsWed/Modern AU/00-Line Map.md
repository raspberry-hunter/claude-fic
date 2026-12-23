---
title: Line map and repo plan
status: claude-draft
placement: Reference document, not fiction. Compiled 8 December 2026 from the Martin-modern-AU Project (214 docs), the Series Bible, and C's recorded rulings, for the move to a folder in C's Git-synced Obsidian vault, worked on by Claude Code. Revised the same day after C's answers on scope, location, per-folder line files and EPUB trunks, and again after her decisions on EXTRAs (they live with their line, carry a `kind:` field, and are marked as extras in the EPUB).
summary: Every line and every file in the modern AU, where each line branches, the folder structure (one folder per line, each with a line file saying where it comes from), the cleanup to do before and during the move, where C's rulings go, and the EPUB decisions Claude Code should propose for C's approval.
---

# Line map and repo plan

## 0. What this is for

The modern AU is moving out of the claude.ai Project into a folder in C's Git-synced Obsidian vault, which Claude Code (CC) looks after, with a script that builds EPUBs for her e-reader. This doc is the map CC starts from. Keep it current: when a new line or installment is added, add it here and to that line's line file (§3.1).

**Authority.** C's rulings come first, then the installment text, then the Series Bible, then this map. Where this map disagrees with a file's front matter, check the file and fix whichever is wrong.

**Scope.** The modern AU only, including its two separate series, Active Comparator (AC) and Inception Cohort (IC). The period lines are being handled in another project and don't come into this folder.

**Count.** The Project holds 214 docs. 211 move: 207 fiction files (installments, side pieces, retired drafts) and 4 modern-AU reference docs. The other 3 are period documents and stay behind (§2.1). There are no outside copies to reconcile; the Project versions are canonical.

**Relation to the Series Bible.** The bible's §10 ("Branches and variants") is out of date: it covers only x16 and the b–e lines. Once this map is in the folder, §10 should point here instead of listing branches itself.

---

## 1. The tree

```mermaid
graph LR
  NCI["NCI 01–06"] --> EOC["EOC 07–13"] --> COR["COR 14–34"]
  EOC -- "09, after §IV" --> J["j line: 09j–17j<br/>therapy"]
  EOC -- "09, after §III" --> K["k line: 09k–23k<br/>Regina"]
  EOC -- "09, after §III" --> L["l line: 09l–28l<br/>Alec pregnant"]
  L -- "after 23l" --> M["m line: 24m–43m"]
  M -- "after 24m" --> O["o line: 25o–35o"]
  M -- "after 29m" --> N["n line: 30n–34n"]
  L -- "replaces 16l on;<br/>no pandemic" --> P["p line: 16p–23p"]
  P -- "after 19p" --> Q["q line: 20q–24q"]
  L -- "after EXTRA-25l-1" --> IC["Inception Cohort<br/>01-IC"]
  COR -- "end of / inside 22" --> V["23 variants:<br/>b c d f g g2 h i r"]
  COR -- "inside 25" --> E["e line: 25e–32e<br/>Ned"]
  AC["Active Comparator<br/>01–08 (trunk)"] -- "at 09" --> ACA["arm A: 09A–21A"]
  AC -- "at 09" --> ACB["arm B: 09B–14B"]
```

Plain-text version, for anywhere the diagram doesn't render:

```
Modern AU
├── Main line: NCI 01–06 → EOC 07–13 → COR 14–34 (+ 22 EXTRAs)
│   ├── 23 variants (branch at end of 22 / inside 22): b, c, d, f, g, g2, h, i, r
│   └── e line (branches inside 25): 25e–32e
├── Off EOC 09:
│   ├── j line (after §IV): 09j–17j
│   ├── k line (after §III): 09k–23k
│   └── l line (after §III): 09l–28l
│       ├── m line (after 23l): 24m–43m
│       │   ├── o line (after 24m): 25o–35o
│       │   └── n line (after 29m): 30n–34n
│       ├── p line (replaces 16l on): 16p–23p
│       │   └── q line (after 19p): 20q–24q
│       └── Inception Cohort (after EXTRA-25l-1): 01-IC
└── Active Comparator (separate premise: Frances meets Alec first)
    ├── trunk 01–08
    ├── arm A 09A–21A
    └── arm B 09B–14B
```

**A note on series codes.** A lettered line keeps the series code of the series it descends from, so every k, l, m, n, o, p and q file is "-EOC", even 43m, which is set in the 2030s. That's fine for filenames, but the code can't be used as a book title. Each line needs its own book title (§5).

---

## 2. Every file, by line

Branch points are as recorded in each file's `placement` field and in C's rulings. "Last written" means the latest file that exists, not that the line is finished; lines C has called finished are marked.

### 2.1 Reference (7, of which 4 move)

| File | What | Moves? |
|---|---|---|
| `claude/00-Modern AU Series Bible.md` | The modern AU bible | yes |
| `claude/00-Modern AU Writing Rules.md` | Writing rules, each with the example it came from | yes |
| `claude/00-NCI Series Plan.md` | Arc 1 plan (its arc 2 section is superseded) | yes |
| `claude/00-EOC Handoff.md` | Arc 2 handoff note | yes |
| `00-Series_Bible.md` | Period bible (*Waves* and everything after) | no: period project |
| `00-Relationships.md` | Period relationships doc | no: period project |
| `01-TNR Four Degrees.md` | A period-line installment (TNR 01) | no: period project |

The modern bible refers to the period bibles as a source of parallels, so it should say where they now live.

### 2.2 Main line (57)

**No Competing Interests, arc 1 (6):** 01 Conceptualization · 02 Resources · 03 Methodology · 04 Investigation · 05 Funding Acquisition · 06 Writing Review and Editing (all `-NCI`). Nov 2015 – Jan 2018.

**Expression of Concern, arc 2 (7):** 07 Supervision · 08 Software · 09 Project Administration · 10 Validation · 11 Data Curation · 12 Formal Analysis · 13 Writing Original Draft (all `-EOC`). Jun 2018 – Mar 2022.

**Correspondence (21):** 14 Double-Blind · 15 Washout · 16 Baseline · 17 Informed Consent · 18 Substantial Amendment · 19 Primary Endpoint · 20 First Patient In · 21 Time to Event · 22 Follow-Up · 23 Confounding · 24 Unblinding · 25 Replication · 26 Database Lock · 27 Participant-Reported Outcome · 28 Deferred Consent · 29 Open-Label Extension · 30 N-of-1 · 31 Contamination · 32 Crossover · 33 Carryover · 34 Matched Pair (all `-COR`). Oct 2017 – 2046. Note that 14 starts *before* EOC ends (14 runs Oct 2017 – Mar 2020).

**Retired draft (1):** `x16-COR Unblinding`, the first 16, replaced by 16 *Baseline* as too romantic too soon.

**Side pieces (22).** `kind` is the front-matter value each will get (§3.2).

| File | Sits after | When | What | kind |
|---|---|---|---|---|
| EXTRA-22-1 Field Trial | 22 | Sep 2025 | First camping trip | side |
| EXTRA-23-1 Best Supportive Care | inside 23 (between IV and V) | Feb 2026 | Flu, one after the other; Iris doesn't catch it | side |
| EXTRA-24-1 Cycle 1 | 24 | May 2026 | Camping, first month trying | side |
| EXTRA-24-2 Off-Label Use | 24 | 2026 | Head-over-heels months, Iris POV | side |
| EXTRA-26-1 Extension Phase | 26 | May 2029 | Camping with Felix at two | side |
| EXTRA-26-2 Query Resolution | 26 | 2029–30 | Reggie works with Hugh and Moira | side |
| EXTRA-27-1 Selection Bias | 27 | 2032–34 | Maths club, part 1 | side |
| EXTRA-27-2 Counterfactual | 27 | 2032–34 | Maths club, part 2 | side |
| EXTRA-27-3 Learning Curve | 27 | 2033–38 | Reggie learns to teach | side |
| EXTRA-28-1 Equipoise | 28 | 2038 | Iris comes round to Reggie | side |
| EXTRA-28-2 Loss to Follow-Up | 28 | 2033–40 | Hattie's POV on her parents' divorce | side |
| EXTRA-28-3 Re-Consent | 28 | later | How Hattie turns out | side |
| EXTRA-29-1 Play of Chance | 29 | 2030–32 | Frances watches Cath fail to stop Owen | side |
| EXTRA-29-2 Cumulative Incidence | 29 (spans 21–32) | 2024–40 | Each sees the other in the children; Felix's leaning | side |
| EXTRA-31-0 Screen Failure | 31 | 2020 | Alec's pandemic, alone | side |
| EXTRA-31-0b Last Observation Carried Forward | 31 | 2020–32 | Alec alone, up to meeting Callum | continuation (of 31-0) |
| EXTRA-31-1 Run-In | 31 | 2032–33 | Alec meets Callum | side |
| EXTRA-31-1b Late Responder | 31 | 2032–33 | Slower courtship, depression recovery | **alternate** (of 31-1) |
| EXTRA-31-2 Assent | 31 | 2033–34 | Alec and Rory | side |
| EXTRA-31-3 Maintenance | 31 | 2035–36 | Living together | side |
| EXTRA-31-3b Interim Analysis | 31 | 2037–44 | The bicycle, the river walk | continuation (of 31-3) |
| EXTRA-31-4 Debriefing | 31 | 2044 | Rory is told Alec's past | side |

Note the `b` suffix means two different things here: an alternate take (31-1b) and a continuation (31-0b, 31-3b). The `kind` field fixes that without renaming anything (§3.2).

### 2.3 The 23 variants (20)

Alternate ways for Reggie and Frances to get together. All replace 23 (and sometimes 24). Several assume **the neck rub at the end of 22 never happened**, so they branch *inside* 22, not after it.

| Line | Files | Branches | Premise |
|---|---|---|---|
| b | 23b Informative Censoring · 24b Stopping for Benefit | end of 22 | Experiment: 23/24 rewritten blind from the same prompt. Not to be revised. |
| c | 23c Protocol Deviation · EXTRA-23c-1 Source Data | end of 22 | Reggie can't stop the neck rubs; Source Data is Bryony's POV |
| d | 23d Allocation Concealment · 24d Dose Escalation | end of 22 | One bed at a wedding, Iris away |
| f | 23f Sensitivity Analysis | inside 22 (no neck rub) | Priya's wedding, neither aware; alternate to 23d |
| g | 23g Matching Placebo · EXTRA-23g-1 Hawthorne Effect | inside 22 (no neck rub) | Fake dating at a York methods meeting |
| g2 | 23g2 Delayed Start · EXTRA-23g2-1 Open Session | inside 23g (that evening) | Nothing happens at York; the train home; Open Session is Iris POV |
| h | 23h Patient Preference | inside 22 (no neck rub) | Iris wants Mummy and Daddy in the big bed |
| i | 23i Unscheduled Visit · EXTRA-23i-1 Observer Bias · x23i-IV Dream (physical) | alternate ending to 23h | Frances finds Reggie asleep in her bed; Observer Bias is the conference after |
| r | 23r Positive Rechallenge · 24r Steady State · 25r Observer-Reported Outcome · EXTRA-25r-1 Equivalence Margin · 26r Treatment Interruption | inside 22 (no neck rub) | They keep falling asleep on each other, then start arranging it; going slowly; the day after, seen by everyone else; Equivalence Margin is the flu, apart and then together; Treatment Interruption is trying to get back to it afterwards |

`x23i-IV Dream (physical)` is an unused alternate version of 23i's dream section, kept as a source of physical detail. (There was also an `x23i-IV Dream (original)`; on 9 December 2026 it turned out to be word for word the opening of 23i §IV, so it was removed. It is in git history.)

### 2.4 e line: Ned (9)

Branches inside 25 at "And there he was." (25 §I–II and §III up to that line stand). The second child is Ned, with cousin Owen's temperament. C called 31e "a great cap"; 32e closes it.

25e Accrual · 26e Stopping Rule · 27e Delegation Log · 28e Interaction Effect · EXTRA-28e-1 Historical Control · 29e Adjudication · 30e Dose-Finding · 31e Data Access Request · 32e Cross-Fostering (all `-COR`)

### 2.5 j line: therapy (10)

Branches from 09 after §IV (the night Reggie comes home from Manchester). Reggie and Alec see Gwen Ellery before Alec burns it down. C: "17j is basically the end."

09j Visualization · 10j Embargo · 11j Single-Blind Review · 12j Major Revision · 13j Response to Reviewers · 14j Corrigendum · 15j Open Review · 16j Rapid Communication · 17j Acknowledgements · EXTRA-17j-1 Post-Publication Peer Review (the j line's board) (all `-EOC`)

### 2.6 k line: Regina (19)

Branches from 09 after §III (the hotel bar in Manchester). Reggie is a woman, Regina; Limen events about six months earlier; she's pregnant when she leaves; Ruth b. March 2020; they reconcile in 17k; second child Anna.

09k Equal Contribution · 10k Preprint · 11k Competing Interests · 12k Figure Legend · 13k Corresponding Author · 14k Data Availability · 15k Desk Rejection · EXTRA-15k-1 Supplementary Material · EXTRA-15k-1-2 Overfitting · 16k Impact Factor · EXTRA-17k-0 Maximum Tolerated Dose · 17k Resubmission · EXTRA-17k-1 Accepted Manuscript · 18k Proof Corrections · 19k Second Edition · 20k Version of Record · 21k Inclusion Criteria · 22k Limitations · 23k Retraction Watch (all `-EOC`)

### 2.7 l line: Alec pregnant (23)

Branches from 09 after §III. Alec is a woman and is the one pregnant; Jonah b. March 2020; lockdown together; the washout; reconcile in 24l; Clara later.

09l Cover Letter · 10l Under Review · 11l Nothing to Declare · 12l Data Not Shown · 13l Sealed Envelope · 14l Altmetric · 15l Ahead of Print · 16l Author Order · 17l Rebuttal · 18l Suggested Reviewers · 19l Crossover · 20l Protocol Deviation · 21l Household Contact · 22l Database Lock · 23l Washout Period · 24l Unblinding · EXTRA-24l-1 Open Label · EXTRA-24l-2 Replication · 25l Reviewer 2 · EXTRA-25l-1 Expression of Interest · 26l Assent · 27l Plain Language Summary · 28l Point-by-Point Response (all `-EOC`)

### 2.8 m line: they separate for good (20)

Branches from the l line after 23l: the washout fails, they choose "easier", co-parent Jonah. Reggie ends up with Frances, Alec with Callum (and Rory).

24m Outcome Switching · 25m Investigators Meeting · 26m Consensus Statement · 27m Repeated Measures · 28m Cluster Randomisation · 29m Exclusion Criteria · 30m Proxy Consent · 31m Residual Confounding · 32m Null Result · 33m Feasibility Study · 34m Case Report · 35m Alternate Allocation · 36m Rescue Medication · 37m Intercurrent Events · 38m Time to Event · 39m Discussion · 40m Multicentre Trial · 41m Non-Inferiority · 42m Prospective Registration · 43m Signed and Dated (all `-EOC`)

(39m was planned as the arc ending; 40m–43m came after.)

### 2.9 n line: Reggie and Callum, Alec and Frances (5)

Branches from the m line after 29m.

30n Misclassification · 31n Net Reclassification · 32n Run-In Period · 33n Dose-Response · 34n Grey Literature (all `-EOC`)

### 2.10 o line: mixed, cooling (11)

Branches from the m line after 24m: close at first, then cooling. Jonah arranges his parents; the maths slide; Rory.

25o Attrition · 26o Last Observation Carried Forward · 27o Missing Not at Random · 28o Collateral History · 29o Effect Modification · 30o Surrogate Endpoint · 31o Masking · 32o Intention to Treat · 33o Serious Adverse Event · 34o Root Cause Analysis · 35o Signal Detection (all `-EOC`)

Title clashes to know about: 26o and EXTRA-31-0b share the title *Last Observation Carried Forward*; 32o and 11B-AC share *Intention to Treat*; 31o and 08-AC share *Masking*; 33o and 11A-AC share *Serious Adverse Event*. Filenames differ, so nothing breaks, but a table of contents shouldn't rely on titles alone.

### 2.11 p line: parallel parenting, no pandemic (8)

Branches off the l line at 16l: in this AU the pandemic never happens, so Reggie never moves in and the hurt calcifies. Follows 15l, replaces 16l onward. Ends on the launderette (23p).

16p Parallel Group · 17p Schedule of Assessments · 18p Declaration of Interests · 19p Corrigendum · 20p Interim Analyses · 21p Carryover Effect · 22p Without Giving a Reason · 23p Head-to-Head (all `-EOC`)

### 2.12 q line: parallel parenting kept (5)

Branches from the p line after 19p: Reggie and Alec stay parallel. Ends on the graduation photo (24q).

20q Regression to the Mean · 21q Contamination · 22q Retention · 23q Disclosure · 24q Paired Design (all `-EOC`)

### 2.13 Inception Cohort: Clara at boarding school (1)

A new series (own code, numbered from 01) set after EXTRA-25l-1 in the l line. In the manner of Antonia Forest's Marlow books.

01-IC Table 1

### 2.14 Active Comparator (36, one of them an alternate; EXTRA-13A-1 and EXTRA-10B-1 added 21 December 2026; 14B, EXTRA-12B-1 to 12B-4 and EXTRA-14B-1 and EXTRA-12B-4-alt added 22 December 2026)

A separate AU: Frances meets Alec first (Alec takes Hugh's place); Reggie and Hugh are a short, undramatic pair; the board runs with setter and thirdline. Forks into two arms at 09. Arm B (they make it work) was written first.

**Trunk (8):** 01 Charter · 02 Conditional Power · 03 Closed Session · 04 Futility Boundary · 05 Recommendation to Modify · 06 Prespecified · 07 Safety Signal · 08 Masking (all `-AC`)

**Arm A, Frances leaves; Reggie and Frances; Alec and Callum (14):** 09A Protocol Violation · 10A Withdrawal of Consent · 11A Serious Adverse Event · 12A Partial Response · 13A Outcome Assessor · EXTRA-13A-1-AC Causality Assessment · 14A Age-Matched Control · 15A Concordance · 16A Pooled Analysis · 17A Dose Reduction · 18A Multiple Membership · 19A Protocol Amendment · 20A Debriefing · 21A Site Transfer

**Arm B, Frances and Alec make it work (13):** 09B Emergency Unblinding · 10B Long-Term Follow-Up · EXTRA-10B-1-AC Expedited Reporting · 11B Intention to Treat · EXTRA-11B-1-AC Inter-Rater Reliability · 12B Confirmatory Trial · EXTRA-12B-1-AC Investigators' Meeting · EXTRA-12B-2-AC Adaptive Design · EXTRA-12B-3-AC Tipping Point · EXTRA-12B-4-AC Personal Communication (numbers and kinds provisional) · 13B Preference Arm · 14B External Validity · EXTRA-14B-1-AC File Drawer (number and kind provisional)

**Arm B, alternate (1):** EXTRA-12B-4-AC-alt Add-On Design (a what-if from 2030; not in the sequence or the book)

15A was inserted later and the old 15A (*Pooled Analysis*) renumbered to 16A, so if any notes say "15A Pooled Analysis", they mean 16A.

### 2.15 Totals

| Group | Files |
|---|---|
| Reference (moving) | 4 |
| Main line (incl. x16 and 22 EXTRAs) | 57 |
| 23 variants | 16 (15 since the duplicate dream was removed, §4.3) |
| e | 9 |
| j | 10 |
| k | 17 |
| l | 23 |
| m | 20 |
| n | 5 |
| o | 11 |
| p | 8 |
| q | 5 |
| IC | 1 |
| AC | 27 |
| **Moving** | **211** (the 8 December import; EXTRA-23-1 and EXTRA-29-2 were written here afterwards) |
| Period docs (staying behind) | 3 |
| **Project total** | **214** |

---

## 3. Folder structure

One folder per line, flat, not nested by lineage. The m line branches off the l line, and the n and o lines off the m line, but nesting folders that way (`eoc/l/m/n/`) gets deep fast and buries the newest lines. Where a line comes from is written in its line file (§3.1), in this map, and in front matter; folders are just for finding things.

Filenames stay exactly as they are. They're referenced in every bible, ruling and past chat, and moving them into folders doesn't need renames. (The few genuine naming problems are in §4.3.)

The whole thing sits under one top-level folder in the vault, so it doesn't mix with other notes. The name below is a placeholder.

```
<vault>/Modern AU/                top-level folder in the vault
├── CLAUDE.md                     house rules for Claude Code (§4.6)
├── README.md                     what's here, how to build
├── 00-Line Map.md                this document
│
├── reference/                    Series Bible, Writing Rules, NCI Series Plan, EOC Handoff
│
├── main/
│   ├── 00-Line main.md
│   ├── 00-Rulings main.md
│   ├── 1-nci/                    01–06
│   ├── 2-eoc/                    07–13
│   └── 3-cor/                    14–34, x16, and the 20 main-line EXTRAs
├── cor-23-variants/
│   ├── 00-Line 23 variants.md    covers all nine; one section each
│   ├── 00-Rulings 23 variants.md
│   └── b/  c/  d/  f/  g/  g2/  h/  i/  r/
├── e-ned/
├── j-therapy/
├── k-regina/
├── l-alec-pregnant/
├── m-separate/
├── n-callum-frances/
├── o-mixed/
├── p-parallel/
├── q-parallel-kept/
├── ic-inception-cohort/
├── ac-active-comparator/
│   ├── 00-Line AC.md
│   ├── 00-Rulings AC.md
│   ├── trunk/  arm-a/  arm-b/
│
├── tools/
│   ├── file-manifest.csv         folder, line and kind for every Project doc
│   ├── import_project_docs.py    copies the docs in from the claude.ai export
│   ├── check_files.ps1           checks front matter, line files and this map (§4.2)
│   ├── build_epubs.ps1           builds the EPUBs into dist/ (§5, §6a)
│   └── epub.css                  their stylesheet
└── .gitignore                    keeps built EPUBs out of git
```

Every line folder (e-ned, j-therapy and so on) has its own `00-Line x.md` and `00-Rulings x.md` at the top, like `main/` does. **Every EXTRA lives in its own line's folder**, beside the installments it belongs to; the main line's are in `3-cor/`, since all 20 are numbered off COR installments. (They sort after the numbered files, since `E` comes after digits, so they don't get in the way.) Retired drafts (`x16`, the two `x23i-IV` files) also stay beside their line and are left out of builds by default.

**Names.** The `00-` prefix follows the house convention for reference docs and sorts the line file to the top of each folder. The line letter is in the name (`00-Line k.md`, not `00-Line.md`) so that each is unique in the Quick Switcher and search, and so that two open tabs can be told apart.

**Vault and git practicalities.**
- **Built EPUBs shouldn't go into the vault's git history**, where every rebuild would add megabytes for ever. The folder's own `.gitignore` already ignores `dist/` and `*.epub` (git honours a `.gitignore` in a subfolder), but building to a folder outside the vault is simpler still.
- Obsidian ignores `.py` and `.yaml` files in its file list by default, so `tools/` won't clutter the sidebar.
- Start Claude Code from inside `Modern AU/`, so that it picks up this folder's `CLAUDE.md` and treats the folder as the project. It should only commit files inside this folder, since it's sharing a repo with the rest of the vault.
- The Mermaid diagram in §1 renders in Obsidian's reading view.

### 3.1 What goes in each line file

One per line, at the top of the line's folder. It's the answer to "where does this come from?", and it doubles as the source for the EPUB (§5), so there's one place to update, not two.

```markdown
---
title: k line
line: k
book_title: (to be decided; §5)
branches_from: 09-EOC Project Administration
branch_point: after §III (the hotel bar in Manchester)
status: open        # open, or finished if C has said so
---

# k line: Regina

## Where it comes from
One paragraph: the parent line, the branch point, and the one big thing that changes.

## Previously
What a reader needs to know at the branch point, as prose, in the house style:
what has happened on the parent line up to here, and what is different now.
This is what opens the EPUB.

## Reading order
1. 09k-EOC Equal Contribution
2. 10k-EOC Preprint
…
(EXTRAs listed where they're read, marked as extras. Alternates and x files listed separately, marked as not in the book.)

## Branches off this line
- (none yet), or e.g. in the l line file: m line (after 23l), p line (replaces 16l on), IC (after EXTRA-25l-1)
```

The main line's file says it's the root, and its "Previously" is empty. The 23-variants file has one section per variant with its own branch point and "Previously", since each variant becomes its own section of one book. The AC file covers the trunk and both arms.

### 3.2 EXTRAs: what kind each one is

"EXTRA" has been used for two different things: side pieces (missing scenes, other POVs, companion pieces) and, once, an alternate take. Sorted, all 45 EXTRAs are (32 at the move, plus EXTRA-17k-0, added 10 December 2026, EXTRA-23-1, added 16 December 2026, EXTRA-29-2, added 17 December 2026, EXTRA-15k-1-2 and EXTRA-25r-1, added 18 December 2026, EXTRA-13A-1-AC and EXTRA-10B-1-AC, added 21 December 2026, and EXTRA-12B-1-AC to EXTRA-12B-4-AC, EXTRA-14B-1-AC and EXTRA-12B-4-AC-alt, added 22 December 2026):

| kind | Meaning | Files |
|---|---|---|
| `side` | A missing scene or companion piece on its own line. Read in place, or skipped. | 40 files: every EXTRA not listed below |
| `continuation` | Part 2 of a side piece. | EXTRA-31-0b (of 31-0), EXTRA-31-3b (of 31-3), EXTRA-15k-1-2 (of EXTRA-15k-1) |
| `alternate` | A second take on something that already exists. Not read in sequence. | EXTRA-31-1b Late Responder (of EXTRA-31-1 Run-In), EXTRA-12B-4-AC-alt Add-On Design (of AC arm B, from EXTRA-12B-4-AC on) |

The side pieces by line: main (19, in the table in §2.2); c (EXTRA-23c-1); g (EXTRA-23g-1); g2 (EXTRA-23g2-1); i (EXTRA-23i-1); r (EXTRA-25r-1); e (EXTRA-28e-1); j (EXTRA-17j-1); k (EXTRA-15k-1, EXTRA-17k-0, EXTRA-17k-1); l (EXTRA-24l-1, EXTRA-24l-2, EXTRA-25l-1); AC arm A (EXTRA-13A-1-AC); AC arm B (EXTRA-10B-1-AC, EXTRA-11B-1-AC, EXTRA-12B-1-AC, EXTRA-12B-2-AC, EXTRA-12B-3-AC, EXTRA-12B-4-AC, EXTRA-14B-1-AC).

The other real alternates already have their own markers: the `x` files (retired or kept for comparison) and the 23 variants (their own folder).

**The fix is in front matter, not filenames.** Every EXTRA gets `kind: side`, `kind: continuation` or `kind: alternate`, and alternates and continuations also say what they belong to:

```yaml
kind: alternate
alternate_of: EXTRA-31-1 Run-In
```
```yaml
kind: continuation
continues_piece: EXTRA-31-0 Screen Failure
```

Existing filenames stay as they are, since everything refers to them.

**Naming rule for new files:**
- A side piece: `EXTRA-NN-n Title`, as now.
- A continuation gets a number, not a letter: `EXTRA-31-0-2`, not `31-0b`.
- An alternate says so: `EXTRA-31-1-alt Title`.
- Letters after a number (`b`, `g2`) are reserved for lines.

---

## 4. Cleanup

### 4.1 The move

1. **Copy the 211 docs out of the Project exactly, not by retyping.** Done 8 December 2026: all 215 Project docs were downloaded from the Project's docs list on claude.ai with a SHA-256 checksum each, every checksum verified, and `tools/import_project_docs.py` placed the 211 modern-AU files using `tools/file-manifest.csv`. Each file is byte for byte what was in the Project, apart from `line:` and `kind:` added to its front matter.
2. Write a line file (§3.1) and a rulings file (§4.5) for each folder. (Done 8 December 2026: drafts of all 13 of each are in the folder. The "Previously" notes were checked against the text on 9 December 2026 and corrected; they await C's review.)
3. After the move, the Project can be slimmed down to what a chat needs: the bible, the Writing Rules, this map, and whatever line is being worked on.

### 4.2 Front matter

Every file already has `title`, `series`, `order`, `status`, `placement` and `summary`, and most have `continues`. With branch points in the line files, the per-file fixes are small:

- **Add `line:` to every file** (`main`, `b` … `i`, `e`, `j` … `q`, `ic`, `ac-trunk`, `ac-a`, `ac-b`), so a script can check that each file is in the right folder and in its line file's reading order.
- **Add `kind:` to every EXTRA** (`side`, `continuation` or `alternate`, with `alternate_of:` or `continues_piece:` where needed), as set out in §3.2.
- **`order` isn't sortable** (`11`, `9k`, `EXTRA-17j-1`, `16A`). Since the line file's reading order now decides the order, nothing needs to sort on it; leave it as a human label.
- **`status` has commentary in it** in some files (e.g. `claude-draft (alternate line e, branching from 25)`). Clean it back to `claude-draft` / `my-draft` / `collaboration-draft` and move the commentary into `placement`. (Done 9 December 2026: 41 files; the commentary now opens their `placement`, and the two x23i files that had no `placement` got one.)

CC should write a validator: every file has the required fields; every EXTRA has a `kind`; every file appears in exactly one line file's reading order (or its not-in-the-book list); every `branches_from` names a real file; and every file is listed in this map.

(Done 9 December 2026: `tools/check_files.ps1`, in PowerShell because Python isn't installed on this machine. Run it with `powershell -ExecutionPolicy Bypass -File "tools\check_files.ps1"`. It also checks that `status` is one of the three allowed values, that each `kind` fits its file name, and that `line` matches the folder. First run: no problems.)

### 4.3 Naming problems worth fixing

- **`b` means two things in EXTRA names.** 31-1b is an alternate take of 31-1; 31-0b and 31-3b are continuations. Settled: fixed with the `kind:` field, no renames, and a clearer naming rule for new files (§3.2).
- **`x23i-IV Dream (original)`** may duplicate 23i §IV now that the original was restored. If they're identical, drop it. (Done 9 December 2026: all 560 words were the opening of 23i §IV, word for word; removed.)
- **Four title clashes** (§2.10). Harmless in filenames, but the EPUB contents should show the number too.

### 4.4 Markdown for EPUB

Things CC should check across the files before writing the build:

- Heading levels: `# Title`, then `## I.` sections. Board threads use `##` headings too (e.g. `## The Error Term › Small good news`), which will clutter an EPUB contents page unless the script only takes the title and section numerals.
- Found documents: board posts (bold handles, timestamps), DMs, minutes, a draft agreement with comments, tables. They need a little CSS to read well on an e-reader.
- Scene breaks (`---`), and the front matter itself, which must not leak into the book text.
- Blank lines between list items (C's standing rule, because single line breaks run together on her screen) should survive conversion.

### 4.5 Rulings: where they go

C's rulings are in Claude's notes for this Project, not in the files, and a Claude Code session won't be able to see those notes. They go into the folder as one `00-Rulings x.md` per line folder, plus anything that holds across lines lifted into the Writing Rules.

| Notes file | Covers | Goes to |
|---|---|---|
| modern-au | Main line NCI/EOC/COR (premise, arcs, every installment's rulings, x16, the b and d experiments) | `main/00-Rulings main.md` |
| modern-au-alec | Alec's years alone (EXTRA-31-0, 31-0b, 31-1b) | `main/00-Rulings main.md`, own section |
| modern-au-hattie | Hattie (EXTRA-28-2, 28-3) | `main/00-Rulings main.md`, own section |
| modern-au-hugh | Hugh and Moira (EXTRA-26-2; EXTRA-23g-1) | main, with the 23g part copied to the 23 variants |
| modern-au-23f, -23g, -23h, -23i | f, g, g2, h, i | `cor-23-variants/00-Rulings 23 variants.md` |
| modern-au-owen-line | e line | `e-ned/` |
| modern-au-j-line | j line | `j-therapy/` |
| modern-au-fem-alec | k and l lines (one file now) | split between `k-regina/` and `l-alec-pregnant/` |
| modern-au-l-branch-frances, modern-au-m-line | m line (the first is the planning version of the second) | merged into `m-separate/` |
| modern-au-n-line | n line | `n-callum-frances/` |
| modern-au-o-line | o line | `o-mixed/` |
| modern-au-high-conflict-line | p and q lines (one file now) | split between `p-parallel/` and `q-parallel-kept/` |
| clara-boarding-school | IC | `ic-inception-cohort/` |
| frances-alec-au | AC | `ac-active-comparator/` |
| branching-fics | C's tastes and working style across all her fic | `CLAUDE.md` |

**Gaps.** There are no separate notes for the c line (23c, EXTRA-23c-1); whatever was ruled is in the main-line notes or only in past chats.

**Rulings that hold across lines** and should be checked against the Writing Rules (they may already be there):
- Jean doesn't bring Reggie coffee; after the logistics business he brings hers (ruled on 23i, "applies beyond 23i").
- Names and smiles go on visors, not gowns (ruled in the j line, applied to EXTRA-31-0).
- Pascual could never have an affair; he'd tell Marguerite within ten minutes (ruled in the k line).
- Alec uses contractions except when hiding something or under strain (ruled in AC and the j line; already in the bible).
- Messages must make sense to the person they're written to (main line; already in the rules).

**Format.** Keep the rulings as they are now, dated, one per line, with C's own words where she gave them. When a later ruling supersedes an earlier one, say so on the later one rather than deleting the earlier, so the history stays readable.

### 4.6 CLAUDE.md for the folder

What CC should know on every session:

- The project instruction: push back when something doesn't make sense or there's a better way; say so when an idea is good; "authorial fiat" ends the discussion. Internal consistency to the modern story beats the bibles. Plans are changeable.
- C's tastes and working style (from the branching-fics notes): intense people, taking them apart and putting them back together working better; consent matters a great deal; she rarely wants the terrible story; she likes to start drafting from a broad outline and see where it goes.
- Order of authority: rulings, then text, then bible, then this map.
- File conventions (naming, front matter, `x` prefix, EXTRA numbering) from Series Bible §1, and the Writing Rules.
- When adding an installment: update the line file, the line's rulings file and this map in the same commit.
- Commit per installment or per revision, so revisions can be recovered from history instead of by keeping `x` copies. Commit only files inside this folder.

---

## 5. EPUB: decisions for Claude Code to propose

The EPUBs are for C's own reading. A branch book does **not** include its parent line; it opens with the "Previously" note from the line file, then the line's own files. CC should look at the actual word counts, propose a plan, and wait for C's approval before building. My leanings are given so there's something to push against.

1. **One book per line, built from the line file.** The line file's reading order is the manifest. Where a line is too long for one book, the line file can mark split points.

2. **The "Previously" notes need writing.** They're the one piece of new prose the move needs (§3.1). They should be short, in the house style, and say both what happened before the branch and what's different. A few need care:
   - The e line branches mid-section in 25, so its note has to cover the first part of 25. (Decided 9 December 2026: the e book opens with 25 itself, from the start up to "And there he was.", as a prologue; the note now covers only what comes before 25. See the e line file and rulings.)
   - The f, g and h variants assume 22 without the neck rub, which no file shows. Their notes should say so plainly.
   - The k and l lines change who someone *is* (Regina; Alec as a woman), so their notes should say so up front, before the reader meets a familiar name with the wrong pronoun.

3. **How to split the main line.** Probably NCI + EOC as one book and COR as another, depending on word counts. If COR is too long for one comfortable book, split at 26 (the wedding).

4. **EXTRAs are marked as extras while reading, and easy to skip** (C's requirement). Side pieces and continuations are read in place, after the installment they're numbered for, but C should always know she's in one and be able to jump past it. Suggested mechanics, for CC to try and C to approve:
   - A label above the title on the piece's first page, e.g. *Extra · side piece to 31* (or *Extra · continues "Screen Failure"*).
   - A "Skip to next installment →" link right under the label, going to the next non-extra in the book. (EPUB internal links work on most e-readers; worth checking on C's.)
   - In the contents page, extras indented under the installment they follow, with the same label, so the main sequence reads cleanly down the left.
   - Optionally a slightly different title style for extras, so the difference shows at a glance even without reading the label.

5. **Decision: where the Alec pieces go.** EXTRA-31-0 to 31-4 run from 2020 to 2044, but all hang off 31, so reading them in place puts a 2020 piece in the middle of 2044. Options: (a) in place after 31, as numbered; (b) as their own section at the end of the COR book; (c) as a short book of their own. **Lean: (b).**

6. **Decision: where the alternate goes.** EXTRA-31-1b Late Responder is a second take on 31-1, so it can't be read in sequence. Options: (a) in an "Alternates" section at the end of the book it belongs to, labelled *Alternate · second take on "Run-In"*; (b) in an "Outtakes" book with the `x` files; (c) left out. **Lean: (a).** Any future `kind: alternate` file gets the same treatment.

7. **The 23 variants.** One book, a section per variant, each opening with its own "Previously". Include the b experiment, labelled as such.

8. **Book titles.** Each line needs one (the series codes won't do; §1). CC can propose titles in the house style (publication or trial terms) for C to choose from, and record the choice as `book_title` in the line file.

9. **Retired drafts.** The `x` files (x16, x23i-IV Dream (physical)): left out by default, or collected in an "Outtakes" book.

10. **Active Comparator.** Trunk plus arm B and trunk plus arm A as two books, or one book with both arms in sequence? Arm B is short (6 files). Since the books don't repeat parent lines, the natural split is a trunk book, then one book per arm, each arm opening with a "Previously".

11. **Rebuilding.** The script should rebuild only the books whose files have changed, and report a word count per book, so these decisions can be revisited as lines grow.

---

## 6. Settled (8 December 2026)

- **Scope:** modern AU only, including AC and IC. The period lines go in C's other project.
- **No outside copies:** the Project versions are canonical.
- **Location:** a folder inside C's Git-synced Obsidian vault.
- **Folders:** one flat folder per line, each with a line file saying where the line comes from.
- **EPUBs:** for C's own use; branch books don't include the parent line, but open with a "Previously" note.
- **EXTRAs:** each lives in its own line's folder (the main line's in `3-cor/`, no separate `extras/` folder). Each gets a `kind:` (side, continuation, alternate) in front matter; no renames; new files follow the naming rule in §3.2. In the EPUB, C must always be able to tell she's reading an extra, and be able to skip it.

**Still to decide** (as of 8 December): how the main line splits into books (§5.3); how extras are marked and skipped (§5.4); where the Alec pieces go (§5.5); where the alternate goes (§5.6); book titles (§5.8); retired drafts (§5.9); how AC splits (§5.10). All decided on 9 December: see §6a.

## 6a. Decided (9 December 2026)

- **Reader:** C reads on a Kindle, which gets unstable with very long books. Keep each book under about 135k words (roughly a 490-page paperback), and put each installment in its own file inside the EPUB.
- **Main line (§5.3):** four books. *No Competing Interests / Expression of Concern* (01–13, 77k); *Correspondence, Part 1* (14–25, 77k); *Correspondence, Part 2* (26–29, 104k); *Correspondence, Part 3* (30–34 and the Alec section, 98k). The main line file lists each book's contents.
- **Extras (§5.4):** a missing scene goes after the installment it belongs to, or between the two it falls between, as numbered; strict date order doesn't work, because the COR installments overlap. One set inside an installment (EXTRA-22-1, EXTRA-28-1) goes after it rather than splitting it. A run of extras that tells its own story is collected into one section. Each extra is labelled, has a skip link, and is indented in the contents (to be checked on C's Kindle with the first book).
- **Alec pieces (§5.5):** collected, in order, as a section after 34 in *Correspondence, Part 3*. C, on such collections: "I'd put all of those together."
- **Alternate (§5.6):** EXTRA-31-1b *Late Responder* in an Alternates section at the end of *Correspondence, Part 3*.
- **Titles (§5.8):** the series title, with *Part N* where a series is split. Lines: the line letter and a few words (`line k: Regina`), recorded as `book_title` in each line file; the words are Claude's, from the line names, for C to change if she likes. *Correspondence: the 23 variants*; *Inception Cohort*.
- **Outtakes (§5.9):** only the two `retired` files. Each goes in an Outtakes section at the end of its own book: x16 in *Correspondence, Part 1*, x23i-IV Dream (physical) in the 23 variants book.
- **Active Comparator (§5.10):** two books. *AC, Part 1 - Arm B* (trunk, then arm B, 67k; 119k with 14B, EXTRA-12B-1 to 12B-4 and EXTRA-14B-1); *AC - Arm A* (arm A only, 70k), which opens with the trunk summary in the AC line file.
- **e line:** the book opens with 25 up to "And there he was." (see the e line file).

**Still to do:** check the extra labels, skip links and nested contents on C's Kindle. (The build script, `tools/build_epubs.ps1`, was written on 9 December 2026; first run built all 17 books, each under 130k words.)
