---
title: Line map and repo plan
status: claude-draft
placement: Reference document, not fiction. Compiled 8 December 2026 from the Waves-from-TSE Project (191 docs), the Series Bible, past chats in the Project, and C's recorded rulings, for the move to a folder in C's Git-synced Obsidian vault, worked on by Claude Code. Built to match the modern AU's line map (Sample_LINE-MAP.md) so the two folders can be set up and built the same way.
summary: Every line and every file in the period series (Waves and everything after), where each line branches, which files exist only in past chats, the folder structure (one folder per line, each with a line file saying where it comes from), the cleanup to do before and during the move, where C's rulings go, and the EPUB decisions Claude Code should propose for C's approval.
---

# Line map and repo plan

## 0. What this is for

The period series (*To the Waves My Heart Is Wed* and everything descended from it) is moving out of the claude.ai Project into a folder in C's Git-synced Obsidian vault, which Claude Code (CC) looks after, with a script that builds EPUBs for her e-reader. This doc is the map CC starts from. Keep it current: when a new line or installment is added, add it here and to that line's line file (§3.1).

**Twin project.** The modern AU is making the same move at the same time, with its own map (`00-Line Map.md` in its folder; the copy in this Project is `Sample_LINE-MAP.md`). This map uses the same structure, the same line-file format, the same `kind:` field and the same EPUB approach, so **one build script can serve both folders**. Where the two differ, this map says so.

**Authority.** C's rulings come first, then the installment text, then the Series Bible, then this map. Where this map disagrees with a file's front matter, check the file and fix whichever is wrong. Several branch points below come from the bible and C's notes rather than from the files; those marked *(check)* should be confirmed against each file's `placement` and `summary` before the line files are treated as final.

**Scope.** The period lines only: *Waves*, TSE, TCI, DFL, TNR and its branches (DFLN, TFL, AER, ACR a–m) and *Fellow Feeling*. The modern AU is in its own folder. `Sample_LINE-MAP.md` belongs to the modern project and doesn't move with this one.

**Count.** 251 files move: 244 fiction files and 7 reference docs.

- **190 are in the Project** (183 fiction, 7 reference). The Project's 191st doc is `Sample_LINE-MAP.md`, which stays behind.
- **61 exist only in past chats in this Project** (§2.23). They were delivered as files in those chats and never saved to the Project. They have to be downloaded from the chats, which needs a browser signed in to C's account.
- **A handful of Project files have newer versions in chats** (§4.1). For those, the chat version is canonical.
- C also keeps an older local collection of roughly 50 of these fics in her vault, in about five branch folders. It predates most of this and should be checked against the Project and chat copies, not trusted over them (§4.1).

**Relation to the Series Bible.** Bible §4 (family tree) and §5 (series and lines) overlap with this map, and §0's "Coverage" paragraph is now out of date. It says many installments exist only in C's own files and earlier chats; all of those have now been located (§2.23). Once this map is in the folder, the bible should point here for the tree and file lists and keep only premise and character material.

---

## 1. The tree

```mermaid
graph LR
  W["To the Waves<br/>(C's original)"] --> TSE["TSE 01–09"] --> TCI["TCI 01–25"]
  TCI -- "spin-off after 24" --> DFL["DFL 01–03<br/>John & Nora"]
  TCI -- "at 15: Nov 1946,<br/>the coat" --> TNR["TNR 01–20"]
  DFL -- "replaces 03 on;<br/>TNR world" --> DFLN["DFLN 03–10"]
  TNR -- "Apr 1963, in place of 19" --> TFL["TFL 01–12"]
  TNR -- "1964, in place of 19" --> AER["AER 01, 01b–01f"]
  TNR -- "Feb 1957, in place of 13 on" --> ACR["ACR 01"]
  ACR -- "last line of 01" --> A["a: 02–07<br/>Frank chooses"]
  ACR -- "last line of 01" --> B["b: 02b–08b<br/>bleak"]
  B -- "inside 03b;<br/>no Marguerite" --> E["e: 03e–08e"]
  B -- "inside 05b" --> C["c: 05c–07c"]
  B -- "after 05b" --> I["i: 06i–18id"]
  B -- "inside 07b" --> D["d: 07d–08d"]
  D -- "after 08d;<br/>no Marguerite" --> F["f: 09f + 6 variants"]
  D -- "after 08d" --> G["g: 09g–24g"]
  D -- "after 08d" --> H["h: 09h–14h"]
  I -- "after 07i" --> J["j: 08j–29j"]
  I -- "after 07i" --> M["m: 08m–13m"]
  J -- "same history plus<br/>Jean's secret" --> K["k: 01k–12k4"]
  K -- "after 09k" --> FF["FF 01–16"]
```

Plain-text version, for anywhere the diagram doesn't render:

```
To the Waves My Heart Is Wed (C's original, spring 1953 – 19 May 1954)
└── TSE 01–09 (May–July 1954)
    └── TCI 01–25 (1956 – 31 Mar 1957; epilogue May 1962)
        ├── DFL 01–03 (1957–58), spin-off after TCI 24
        └── TNR 01–20 (Nov 1946 – 1963), forks at TCI 15
            ├── DFLN 03–10 (1958–62): DFL in the TNR world, replaces DFL 03 on
            ├── TFL 01–12 (Apr 1963 – Nov 1970), in place of TNR 19
            ├── AER 01 + forks 01b–01f (1964–1980), in place of TNR 19
            └── ACR 01 (Feb 1957), in place of TNR 13 on; splits at its last line
                ├── a 02–07 (1957–58): Frank chooses
                └── b 02b–08b (1957–72): the bleak line
                    ├── e 03e–08e (from 1964): forks inside 03b; no Marguerite
                    ├── c 05c–07c (1970–71): forks inside 05b
                    ├── i 06i–18id (1970–83): forks after 05b
                    │   ├── j 08j–29j (1974–2003)
                    │   │   └── k 01k–12k4 (1954–2003): j's history plus Jean's secret
                    │   │       └── FF 01–16 (2007–2053; far-future coda)
                    │   └── m 08m–13m (1981–85)
                    └── d 07d–08d (1971–72): forks inside 07b
                        ├── f 09f… (from 1973): no Marguerite; one premise, seven takes
                        ├── g 09g–24g (1973–2003)
                        └── h 09h–14h (1973–74)
```

**A note on series codes.** Every ACR line keeps `-ACR` in its filenames, from 1957 (a) to 2003 (k). That's fine for filenames, but "Account Rendered" can't be the title of twelve books. Each line needs its own book title (§5). This is the same problem as the modern AU's `-EOC` lines.

**There is no l line.** The letters run k, then m. If anything mentions an l line, ask C what she means.

---

## 2. Every file, by line

Branch points are as recorded in the bible, C's rulings and the files' front matter. *(check)* marks a branch point to confirm against the files. **Bold filenames are not in the Project yet**: they're in a past chat (§2.23).

### 2.1 Reference (7, all move)

| File | What | Goes to |
|---|---|---|
| `claude/00-Series_Bible_part1.md` | Bible §§0–4: rules, world, characters, family tree | `reference/` |
| `claude/00-Series_Bible_part2.md` | Bible §§5–8: every line, supporting cast, motifs, open threads | `reference/` |
| `claude/00-Relationships.md` | What makes each pairing tick, by line | `reference/` |
| `claude/00-Writing_Rules.md` | Writing rules, each with the example it came from | `reference/` |
| `REGGIE-calibration-sheet-f.md` | Reggie's voice calibration | `reference/` |
| `PASCUAL-calibration-sheet-f.md` | Pascual's voice calibration | `reference/` |
| `TNR-handoff-note-SPOILERS.md` | TNR continuity and open threads (spoilers) | `reference/` |

The modern AU's bible refers to these as a source of parallels. It should say where they now live.

### 2.2 *To the Waves My Heart Is Wed* (1)

C's original, nine chapters in one file. Charles's POV. `status` should be `my-draft`; flag it if it isn't (Project instruction).

`To The Waves My Heart Is Wed`

### 2.3 TSE, *The Shore Establishment* (9)

Continues from the end of *Waves*. May–July 1954. The canon line: Reggie and Pascual together, "thirty years."

01 A Word With You · 02 The Ninth Day · 03 Material · 04 Plate 214 · 05 Effects · 06 Negative Result · 07 Chumley · 08 Ordinary Time · 09 A Likeness (all `-TSE`)

Filenames 01–07 use spaces (`01-TSE A Word With You.md`) and 08–09 underscores (`08-TSE_Ordinary_Time.md`). See §4.3.

### 2.4 TCI, *The Common Interest* (25)

Continues from TSE 09. 1956 – 31 March 1957, with a May 1962 epilogue (25).

01 Well Kept · 02 Two Questions · 03 The Reference Collection · 04 Accession · 05 Made to Measure · 06 Systematic · 07 Consideration · 08 Section Four · 09 Cold Storage · 10 Disposal · 11 Professional Opinion · 12 Overleaf · 13 Representations · 14 The Fourth Line · 15 Number 197 · 16 Fifty-One Days · 17 Nil · 18 Primary Record · 19 Production · 20 At Liberty · 21 The Inspection · 22 Paragraph Five · 23 The Fourth Case · 24 The Thirty-First · 25 Revised (all `-TCI`)

15 *Number 197* is the 15c version, C's canonical one; versions a and b were drafts and aren't needed. An earlier 17 *Go On* was rejected and replaced by 17 *Nil* and 18 *Primary Record*.

### 2.5 DFL, *Drawn from Life* (3)

John Weald and Nora Benfield, in the TCI world. June 1957 – February 1958. A spin-off that starts after TCI 24.

**01 The Standard** · **02 On Approval** · **03 The Subject Column** (all `-DFL`)

### 2.6 TNR, *The Next Room* (20)

Forks at TCI 15: in November 1946 Prentice doesn't come back for his coat, and Spilsbury and Reggie get together. Starts in 1946 and retells everything from there.

01 Four Degrees · 02 Controls · 03 Habituation · 04 Positive Vetting · 05 Correspondence · 06 The Refinement · 07 Every Item Genuine · 08 In Pairs · 09 Feeding Artefact · 10 The Correction · 11 The Other Animal · 12 Four Months · 13 Available on Application · 14 Entered · 15 The Column · **16 The Second Observer** · **17 Declaration of Interest** · **18 Endpapers** · **19 Save on Certificate** · **20 In Case of Accident** (all `-TNR`)

- 17 (Marguerite) and 18 (Pascual) both retell 1960 – July 1962 from a different POV, so they sit before 16 in story time.
- 20 (November 1962) is set before 19 (April 1963). Reading order is a decision for C (§5.5).
- 01–10 have spaces in their filenames; 11–15 have underscores.

### 2.7 DFLN, *Drawn from Life* in the TNR world (9)

Uses DFL 01–02 as its start and replaces DFL 03 onward. February 1958 – July 1962, alongside TNR 14–15. Nora watches Pascual's crush, Reggie's obliviousness and the Marguerite business. Alec is resident for his fortnights.

03 Noted as Such · **04 Near Work** · **05 In Duplicate** · **06 Joint Reading** · **07 Revised Estimate** · **08 Not Struck Out** · **09 Cohabitation** · **09b Paragraph Nine** · 10 Uncontrolled (all `-DFLN`)

- **09 is an alternate.** 09b is the wedding consistent with TNR 15 and is the one read in sequence. 09 is "one of the speeches Reggie discarded", kept at C's wish. It gets `kind: alternate` (§3.2).
- 10 is Alec's view of the wedding week, a companion to TNR 15.

### 2.8 TFL, *The Fourth Leaf* (13)

Forks from TNR at the death of Gamma, April 1963, in place of TNR 19. Everyone communicates, even if it takes being drunk to start. April 1963 – November 1970.

**01 Gross Findings** · 01b Unblinded · **02 Terms of Appointment** · **03 Collateral History** · 04 Enclosures · **05 In Company** · **06 Resident** · **07 Freely Pass** · **08 In Discussion** · **09 Personal Communication** · **10 Signatories** · **11 Indeterminate** · **12 Continuous Service** (all `-TFL`)

- **01 and 01b.** 01 is the version where Pascual stops Reggie. 01b diverges at half past midnight and replaces everything after, and the rest of the branch follows 01b. **Check whether 01b contains the evening before half past midnight.** If it doesn't, the reading order is "01 up to half past midnight, then 01b". If it does, 01 becomes `kind: alternate`.
- 01b and 04 are in the Project, but the chat's final list calls all 13 "the latest revised version". Compare the Project copies with the chat copies (§4.1).

### 2.9 AER, *An Excellent Reason* (6)

Forks from TNR in 1964, in place of TNR 19 *(check)*. The "polite failure": the application quietly stops going in, and Reggie is understanding in writing. One trunk and five forks, each a different chance taken or missed.

| File | Forks from | When | Premise |
|---|---|---|---|
| **01 No Application Received** | TNR | Sept 1964 – Apr 1972 | The trunk: fourteen quiet years, then finding their way back |
| **01b Insufficient** | 01 | May–June 1967 | Reggie writes the sentence; Alec proposes ending it |
| **01c Interests in Common** | 01 | Sept 1970 | The London symposium breaks Reggie; he goes to Alec's room |
| **01d Change of Address** | 01 | Jan 1975 – Sept 1980 | Nothing taken until Alec retires at 65 to the Bay |
| **01e Accepted with Regret** | 01b, 16 June 1967 | June 1967 – Feb 1970 | Reggie resigns without asking |
| **01f Asked** | 01e, June 1967 | June 1967 – July 1968 | Reggie asks; no to resignation, yes to a year's leave |

(all `-AER`)

Like the modern AU's 23 variants: each fork is a separate reading, not a sequence. A suggested trunk-free ending ("they never find their way back") was discussed in chat only and has no file.

### 2.10 ACR a, Frank chooses (7)

ACR forks from TNR in February 1957, in place of TNR 13 onward *(check whether it forks inside TNR 12, which runs to February 1957)*. **01 is the trunk of every ACR line**; it lives in this folder because a is its direct continuation.

01 Without Prejudice · 02 Private Address · 03 Notice · 04 Under Separate Cover · 05 Conversational Volume · 06 By Permission · 07 Received with Thanks (all `-ACR`). February 1957 – September 1958. Finished.

### 2.11 ACR b, the bleak line (7)

Follows ACR 01. Alec doesn't ask Frank; the canteen sentence; the break-up; the lamp. February 1957 – March 1972. Every other lettered line inherits b's 1957.

02b In Full and Final Settlement · 03b Yours Faithfully · 04b Gone Away · 05b Standing Orders · 06b By Hand · 07b Discharged · 08b Account Closed (all `-ACR`). Finished.

Where the other lines leave it: e inside 03b; c inside 05b; i after 05b; d inside 07b.

### 2.12 ACR c, "let them have a year" (3)

Forks inside 05b, at Marguerite's tracing, September 1970. Terminal illness; Alec comes the instant he knows.

**05c Reply Paid** · **06c Not for Circulation** · **07c For Information** (all `-ACR`)

### 2.13 ACR d, Alec dies first (2)

Forks inside 07b, in the winter of 1971 (07d's own summary: "Forks from *Discharged* in the winter of 1971"). Alec dies 17 February 1971; Reggie heals. March 1971 – October 1972.

07d Carried Forward · 08d Per Pro (all `-ACR`). The f, g and h lines all follow 08d.

### 2.14 ACR e, Reggie and Pascual with Alec alive (8)

Forks inside 03b *(check the exact point)*: Pascual never meets Marguerite, and from 1964 Reggie falls for Pascual without noticing.

03e Interest Accrued · **04e Overdrawn** · **05e Days of Grace** · **06e Joint and Several** · **07e Quittance** · **08e Cleared** (all `-ACR`)

**Retired: an earlier e line (2).** **04e Material Facts** (Nov 1967 – Feb 1968) and **05e By Return** (Apr–May 1970) were a first attempt at 04e–05e. They clash with the canonical 04e and 05e on number. C confirmed (8 Dec 2026) that the run above is canonical. The earlier two move with an `x` prefix, `x04e-ACR Material Facts` and `x05e-ACR By Return`, and are left out of builds, like the modern AU's retired drafts.

Both chats have a 03e. Compare them with the Project copy (§4.1).

### 2.15 ACR f, Reggie and Pascual after Alec, no Marguerite (15)

Follows 08d, but with no Marguerite at the Bay, so Pascual never married. From March 1973. **One premise, seven takes on how they get together.** Each take is its own small line, like the modern AU's 23 variants. Intimate scenes use the f-line anatomy convention (bible §1.2).

| Take | Files | Premise |
|---|---|---|
| f | 09f Windfall · **10f Remarks** | They fall into it and go "wait, wtf??" 10f is the students' view |
| f2 | 09f2 On Demand · **09f2x Remarks** · **09f2y Countersigned** | The kiss isn't interrupted; they have it out. 09f2x is Baptiste's view of that night; 09f2y is Pascual at dawn the next morning |
| f3 | 09f3 Night Safe · **09f3b Sound** · 09f4 At Sight | Shoulder rub, falling asleep together. 09f3b is an alternate take on 09f3 (comic denial over four nights). 09f4 is an alternate ending to 09f3: the Saturday morning, they kiss instead |
| f5 | **09f5 After Date** | They go all the way, then panic over the calf |
| f6 | **09f6 In Counterparts** | Pascual steals the first kiss; each absolves the other |
| f7 | **09f7 Frozen Assets** | The cold trip and hypothermia; Reggie is cross and derailed |
| f8 | 09f8 Reversing Entry · 10f8 Normal Range · 10f8x None of Ours · **11f8 Steady State** | Roles reversed. 10f8x is the students' view; 11f8 is the year after |

(all `-ACR`)

Two title clashes: 10f and 09f2x are both *Remarks*. 09f2 also appears in the chat that has 09f2x and 09f2y. Compare it with the Project copy.

### 2.16 ACR g, Reggie and Win (17)

Follows 08d. After Alec's death Reggie falls for Win Carew; then the Pearl installments. 1973–2003. **Two endings for Pearl, so two sub-lines from 18.**

**Shared, 09g–17g:** 09g Brought Forward · 10g Refer to Drawer · 11g Cleared · 12g Closing Balance · 13g Pin Money · 14g Joint Account · 15g Compound Interest · 16g Reconciliation · 17g Credit Limit

**g1, Samuel Grant:** 18g In Credit

**g2, Sammy Tillerman (Voigt crossover):** 18g2 Foreign Exchange · **20g2 Joint Names** · 19g2 Account Rendered · **21g Earnest Money** · **22g Beneficiary** · **23g Letter of Credit** · **24g Promissory Note**

(all `-ACR`)

- **20g2 is set before 19g2** (June 1998, between 18g2 and 19g2), so it's listed in reading order here.
- **21g–23g are Marcia's POV across 1968–2000s**, running alongside 15g–19g2 in story time. 24g is Ike's POV on Reggie's death. They belong to g2. Where they go in the book is a decision (§5.6).
- **Newer versions in a chat:** 11g (revised), and 17g, 18g, 18g2 and 19g2 (patched for the blue-book "Mummy" line). Use the chat copies (§4.1).
- **Known inconsistency:** 13g still has "before she'd ever met Lloyd", which conflicts with the 1968 doorstep in 21g. Suggested fix: "before they were married."
- Title clashes: 11g *Cleared* and 08e *Cleared*. 19g2 *Account Rendered* is also the series title.

### 2.17 ACR h, Reggie and Clement (6)

Follows 08d. Clement Nembhard, the Lowestoft fisheries scientist; letters, then he retires to the Bay. May 1973 – 1974. Uses the f-line anatomy convention.

**09h In Case of Need** · **10h By Return** · **11h Next of Kin** · **12h Value Received** · **13h Status Enquiry** · **14h Accommodation Bill** (all `-ACR`)

Title clash: 10h *By Return* and the retired x05e *By Return*.

### 2.18 ACR i, Reggie gets over Alec (16)

Forks after 05b, November–December 1970. Alec lives; Reggie finally gets angry at him, answers his letter to close the account, and the lamp goes out. Then Clement and Win, and Reggie as best man. 1970–83.

06i Cost Price · 07i Balance Struck · 08i Opening Balance · 09i Third Party · 10i Accord and Satisfaction · 11i Letters of Advice · 12i Clean Bill · 13i Joint and Several · 14i Acceptance · 15i Correspondent · 16i Per Annum · 17i Passbook · 18i Account Stated · 18ib Account Stated (variant) · 18ic Two Degrees · 18id Address Unchanged (all `-ACR`)

- **18ib is an alternate** final scene for 18i ("I'm warm": Callum). `kind: alternate`.
- 13i *Joint and Several* clashes with 06e.
- The j and m lines fork after 07i.

### 2.19 ACR j, Reggie and Frances (36)

Forks after 07i. Reggie is over Alec, and **has no heart trouble in this line** (the September 1970 collapse was exhaustion). Pascual and Marguerite are married. 1974–2003. Titles are statistics and primate-research terms. Finished (29j is the coda).

**Main sequence (22):** 08j Missing Values · 09j Proximity Index · 10j Censored · 11j Informed Consent · 12j Approach Latency · 13j Ad Libitum · 14j Not at Random · 15j Dispersal · 16j Baseline · 17j Regression to the Mean · 18j Repeated Measures · 19j Stopping Rule · 20j Omitted Variable · 21j Sensitivity Analysis · 22j Inter-Observer Agreement · 23j Time Series · 24j Meta-Analysis · 25j Type II Error · 26j Lost to Follow-Up · 27j Interim Analysis · 28j Pair Bond · 29j Resighting

**Side pieces (14), `kind: side`:**

| File | Sits after | When | What |
|---|---|---|---|
| 19jx Structural Zero | 19j | Feb 1978 | Combination Room: temptation never occurred to him |
| 19jx2 Attributable Risk | 19j | 1978–79 | Lascelles's question |
| 19jx3 Unblinding | 19j | 1978–79 | The Fenwicks' own story |
| 19jy Proceptivity | 19j | Apr 1979 | A woman comes on to Reggie; he doesn't notice |
| 19jz Misclassification | 19j | Oct 1979 | A French visitor courts Frances; she misreads it |
| 19jz2 Consortship | 19j | Feb–Mar 1982 | Marilyn and Henri |
| 19jz3 Hawthorne Effect | 19j | 1982 | Marilyn and Henri, continued |
| 28jw Prior Elicitation | 28j | 1990 | The College betting book |
| 28jx Unobtrusive Measures | 28j | 1990s | Bostock's POV |
| 28jx2 Nearest-Neighbour Distance | 28j | 1990s | Bostock and Irene |
| 28jx3 Record Linkage | 28j | 1990s | Bostock and Irene |
| 28jx4 Snowball Sampling | 28j | 1990s | Bostock and Irene |
| 28jy Latent Variable | 28j | 1990s | Bertram's POV |
| 28jz Focal Sampling | 28j | 1990s | Janet Hepworth's POV |

(22 installments and 14 side pieces make 36 files, all `-ACR`. Dates for the 28j pieces are approximate; take them from each file's `placement`.)

- The 19j side pieces are set 1978–82, between 19j (1976) and 20j (1977) in *number* but after 20j–21j in *time*. In the book they probably read better as a "Cambridge interludes" section after 21j (§5.7).
- 28jx3 and 28jx4 may be continuations of 28jx2 rather than separate side pieces; check and set `kind:` accordingly.

### 2.20 ACR k, Jean finds Charles (17)

Shares j's history, plus a secret: Jean has looked for Charles since 1954 and found him in 1957. 01k–02k run behind j's earlier years; 03k is the Christmas 1977 reveal, after 20j–21j. Then Grace, *Undisclosed*, and Lucy Marsden's biography. **Four endings**, as sub-lines.

**Main sequence:** 01k Search Effort · 02k Encounter History · 03k Known Fate · 04k Response Rate · 05k Home Range · 06k Founder Effect · 07k Recruitment · 08k Open Population · 09k Imperfect Detection

**Endings:**

| Sub-line | Files | Premise |
|---|---|---|
| k | 10k Survivorship | Reggie dies first (1999). FF continues from here |
| k2 | 10k2 Competing Risks · 11k2 Conditional Survival · 12k2 Absorbing State | Frances dies first (March 1999); Joan's year; Reggie's last years in Pascual's spare room |
| k3 | 12k3 Shared Frailty, then **either** 12k3b Stopping Boundary **or** 12k3c Proxy Respondent | Reggie's dementia with Frances alive; 12k3b and 12k3c are alternate outcomes |
| k4 | 12k4 Crossover Design | Reversed: Frances declining |

(all `-ACR`)

**Open question for C:** where k2, k3 and k4 branch from. They change events of 1999 and later, but 07k–09k (1994–2014) assume Reggie died in 1999. So either they branch after 06k, or 07k–09k hold in them with adjustments. 10k2b *Time to Event* was written in chat only, by C's choice, and has no file.

### 2.21 FF, *Fellow Feeling* (16)

Continues the k line after 09k (and the k ending, 10k). 2007–2053, then a far-future coda. Each file's `summary` field defines its title term.

01 Base Rate · 02 Experimenter Effect · 03 Two-Point Discrimination · 04 Perceptual Learning · 05 Population Code · 06 Cross-Modal Matching · 07 Gain Control · 08 Afterimage · 09 Dark Adaptation · 10 Selective Attention · 11 Signal Detection · 12 Ensemble Coding · 13 Absolute Threshold · 14 Weber's Law · 15 Figure and Ground · 16 Change Blindness (all `-FF`)

14–16 move into the far future (a Psi Corps cadet textbook, *The Weather*, the Telepath War). C may want them as their own section or book (§5.8).

### 2.22 ACR m, the Marilyn AU (8)

Forks after 07i, a sibling of j. Reggie reaches Cambridge without having dated Frances; Marilyn, then Frances. 1981–85. m descends from a slightly different line: in 02b Reggie said "I love you" to Alec, but 11m2 has him "never said it."

08m Female Choice · 09m Goodness of Fit · 10m Re-pairing · 11m Sensitization · 11m2 Free-Ranging · 11m3 Carryover Effect · 12m Proximity Maintenance · 13m Joint Distribution (all `-ACR`)

11m2 (the Sunday after the wedding) and 11m3 (the trip home) are ordinary installments slotted in after 11m. They read in sequence; they aren't extras. (Bible part 2 has 11m2 as *Carryover Effect*; the files have it the other way round, as above.)

### 2.23 Files that are only in past chats (61)

All are in chats in this Project. Each chat ends with a message presenting the final versions; take those, not earlier versions further up the chat.

| Chat | Files |
|---|---|
| *Marguerite and Reggie's honeymoon return* (`3060e4df…`) | TNR 16, 17, 18; TFL 01, 02, 03, 05–12 (and newer 01b, 04) |
| *Alec Spilsbury's breaking point* (`ad0de06c…`) | TNR 19, 20; AER 01, 01b, 01c, 01d, 01e, 01f |
| *Homosexuality law changes* (`259cc479…`) | DFL 01, 02, 03; DFLN 04, 05, 06, 07, 08, 09, 09b |
| *Reggie and Spilsbury breakup variants (ACR c-f)* (`6a5f24cd…`) | 05c, 06c, 07c; x04e Material Facts, x05e By Return; 10f Remarks |
| *Reggie and Pascual uninterrupted kiss scene* (`5f072b22…`) | 04e Overdrawn, 05e, 06e, 07e, 08e; 09f2x, 09f2y |
| *09f3b ACR Night Safe amendment* (`406acea1…`) | 09f3b Sound |
| *09f5 intimate scene revision* (`2b379106…`) | 09f5, 09f6 |
| *09f tropey version with Reggie and Pascual* (`5e430e2a…`) | 09f7 |
| *Reggie and Pascual intimate scene* (`6291532e…`) | 11f8 |
| *Reggie's new romance after Alec* (`d39135b7…`) | 20g2 |
| *g-series part 2* (`bde37504…`) | 21g, 22g, 23g, 24g (and newer 11g, 17g, 18g, 18g2, 19g2) |
| *09h-series sequel concept* (`64653dc4…`) | 09h, 10h, 11h, 12h, 13h, 14h |

Full chat IDs are in the Project chat list. Several chats presented files from `/mnt/user-data/outputs/` and later revised them in a scratch folder; if a chat presents the same file twice, the later one wins.

### 2.24 Totals

| Group | Files | Of which only in chats |
|---|---|---|
| Reference | 7 | 0 |
| *Waves* | 1 | 0 |
| TSE | 9 | 0 |
| TCI | 25 | 0 |
| DFL | 3 | 3 |
| TNR | 20 | 5 |
| DFLN | 9 | 7 |
| TFL | 13 | 11 |
| AER | 6 | 6 |
| ACR a (incl. 01) | 7 | 0 |
| ACR b | 7 | 0 |
| ACR c | 3 | 3 |
| ACR d | 2 | 0 |
| ACR e (incl. 2 retired) | 8 | 7 |
| ACR f | 15 | 8 |
| ACR g | 17 | 5 |
| ACR h | 6 | 6 |
| ACR i | 16 | 0 |
| ACR j | 36 | 0 |
| ACR k | 17 | 0 |
| FF | 16 | 0 |
| ACR m | 8 | 0 |
| **Moving** | **251** | **61** |
| Sample_LINE-MAP (modern project, stays) | 1 | |
| **Project total today** | **191** | |

---

## 3. Folder structure

The same rules as the modern AU: **one folder per line, flat, not nested by lineage.** Where a line comes from is written in its line file (§3.1), in this map and in front matter; folders are just for finding things. Lines with several takes (AER, f, g, k) keep them in one folder, with subfolders where there's more than one file per take.

**Filenames stay exactly as they are**, with two exceptions: the retired e files get an `x` prefix (§2.14), and the space-or-underscore inconsistency is left alone unless C wants it fixed (§4.3).

```
<vault>/Waves/                        top-level folder in the vault (placeholder name)
├── CLAUDE.md                         house rules for Claude Code (§4.6)
├── README.md                         what's here, how to build
├── 00-Line Map.md                    this document
│
├── reference/                        bible ×2, Relationships, Writing Rules, calibration ×2, TNR handoff
│
├── waves/                            To the Waves (C's original)
├── tse/                              01–09
├── tci/                              01–25
├── dfl/                              01–03
├── tnr/                              01–20
├── dfln/                             03–10, 09b
├── tfl/                              01, 01b, 02–12
├── aer/                              01, 01b–01f (one folder; the line file has a section per fork)
├── acr-a-frank-chooses/              01–07 (01 is the ACR trunk)
├── acr-b-bleak/                      02b–08b
├── acr-c-a-year/                     05c–07c
├── acr-d-alec-dies/                  07d–08d
├── acr-e-pascual-alec-alive/         03e–08e, x04e, x05e
├── acr-f-pascual/
│   └── f/  f2/  f3/  f5/  f6/  f7/  f8/
├── acr-g-win/
│   └── shared/  g1/  g2/
├── acr-h-clement/                    09h–14h
├── acr-i-over-alec/                  06i–18id
├── acr-j-frances/                    08j–29j and the side pieces
├── acr-k-charles/
│   └── main/  k/  k2/  k3/  k4/
├── ff-fellow-feeling/                01–16
├── acr-m-marilyn/                    08m–13m, 11m2, 11m3
│
└── tools/                            the build script(s), or a link to a shared one (§5.11)
```

Every line folder has its own `00-Line x.md` and `00-Rulings x.md` at the top. In folders with subfolders, the line file covers all the takes, one section each, as the modern AU's 23-variants file does.

**Names.** `00-Line TSE.md`, `00-Line ACR-j.md`, `00-Line FF.md` and so on: the `00-` prefix sorts it to the top, and the line code makes each one unique in Obsidian's Quick Switcher and search.

**Vault and git practicalities** (same as the modern AU):
- Built EPUBs go outside the vault, or into an output folder ignored by a `.gitignore` in `Waves/`.
- Start Claude Code from inside `Waves/`, so it picks up this folder's `CLAUDE.md`. It should only commit files inside this folder.
- If C wants one CC session to look after both folders, start it from the folder above both, with a short `CLAUDE.md` there pointing to each folder's own.

### 3.1 What goes in each line file

Identical in format to the modern AU's (its §3.1), so the build script reads both.

```markdown
---
title: j line
line: j
book_title: (to be decided; §5)
branches_from: 07i-ACR Balance Struck
branch_point: after 07i
status: finished        # open, or finished if C has said so
---

# j line: Reggie and Frances

## Where it comes from
One paragraph: the parent line, the branch point, and the one big thing that changes.

## Previously
What a reader needs at the branch point, as prose: what has happened on the parent
line up to here, and what is different now. This opens the EPUB.

## Reading order
1. 08j-ACR Missing Values
2. …
(Side pieces listed where they're read, marked as extras. Alternates and x files
listed separately, marked as not in the book.)

## Branches off this line
- k line (Jean's secret, alongside j from 1954), m line (sibling, after 07i)
```

The root (*Waves*) has an empty "Previously". Lines with several takes (AER, f, g, k) have one section per take, each with its own branch point and "Previously".

**First drafts of all 21 line files come with this map.** Their "Previously" notes are new prose by Claude and need C's read.

### 3.2 Kinds: side pieces, continuations, alternates

The period files don't use `EXTRA-`, but suffix letters do the same job in several ways at once. `x` means a side piece in the j line (19jx) and, by the modern AU's convention, a retired draft (x04e). `b` means a replacement (TFL 01b, DFLN 09b), a fork (AER 01b), an alternate take (09f3b), a variant scene (18ib) or an alternate outcome (12k3b). `2` means a line (18g2) or a take (09f2).

**The fix is the same as the modern AU's: a `kind:` field in front matter, not renames.** Files without a `kind:` are ordinary installments.

| kind | Meaning | Files |
|---|---|---|
| `side` | Another POV or a companion piece, read in place or skipped | 10f, 09f2x, 10f8x; 19jx, 19jx2, 19jx3, 19jy, 19jz, 19jz2, 19jz3; 28jw, 28jx, 28jx2, 28jx3, 28jx4, 28jy, 28jz |
| `continuation` | Part 2 of a side piece or take | 09f2y (of 09f2); possibly 19jz3 (of 19jz2) and 28jx3–4 (of 28jx2); check |
| `alternate` | A second take on something that exists; not read in sequence | DFLN 09 (of 09b); TFL 01 (of 01b; see §2.8); 18ib (of 18i's final scene); 09f3b (of 09f3); 09f4 (alternate ending of 09f3); 12k3c (of 12k3b) |
| `retired` | Superseded draft, kept for reference, left out of builds | x04e, x05e |

Alternates and continuations also say what they belong to, with the same fields as the modern AU:

```yaml
kind: alternate
alternate_of: 18i-ACR Account Stated
```

AER forks, f takes, g1/g2 and k endings are **not** kinds; they're sub-lines, and live in their line file's sections.

**Naming rule for new files** (shared with the modern AU): a continuation gets a number (`28jx2-2`), an alternate says so (`18i-alt`), and letters after a number are reserved for lines. Existing names stay.

---

## 4. Cleanup

### 4.1 The move

1. **Copy the 190 Project docs** (everything but `Sample_LINE-MAP.md`) into the folders above.
2. **Download the 61 chat-only files** (§2.23). This needs a browser signed in to C's account (the Claude desktop app's browser pane, or Chrome with the Claude extension). Take the final version presented in each chat.
3. **Resolve the version conflicts.** These are in both the Project and a chat, and the chat may be newer:
   - 11g (revised), 17g, 18g, 18g2, 19g2 (patched): **use the chat copies.**
   - TFL 01b and 04; 03e; 09f2: compare, and keep whichever is later. If they differ in substance, ask C.
4. **Check C's old local collection** (~50 files in her vault, about five branch folders). For each, find its counterpart here. Where a local file differs from the Project or chat copy, ask C which wins; don't assume. Local files with no counterpart should be listed for C.
5. Write a line file (§3.1) and a rulings file (§4.5) for each folder. Drafts of the line files come with this map.
6. After the move, the Project can be slimmed down to what a chat needs: the bible, Relationships, the Writing Rules, this map, and the line being worked on. (It's at about 97% of its knowledge limit now.)

### 4.2 Front matter

Every file has `title`, `series`, `order`, `status`, `placement` and `summary`. The per-file fixes:

- **Add `line:` to every file**: `waves`, `tse`, `tci`, `dfl`, `tnr`, `dfln`, `tfl`, `aer`, `acr-a` … `acr-m`, `ff`. For lines with takes or endings, use the sub-line: `aer-01b`, `acr-f2`, `acr-g2`, `acr-k3` and so on.
- **Add `kind:` where §3.2 says**, with `alternate_of:` or `continues_piece:`.
- **Check `status`.** *Waves* should be `my-draft`; most others are `claude-draft`; TCI 15 is `collaboration-draft`. Any status carrying commentary should be cleaned back to the three values.
- **`order` isn't sortable** (`7d`, `19jx2`, `01b`). The line file's reading order decides order, so leave `order` as a human label.
- **Some files may lack `placement` or `summary`**, particularly the older chat-only ones. The validator will find them.

CC should write the same validator as for the modern AU: every file has the required fields; every `kind` is valid; every file appears in exactly one line file's reading order or not-in-the-book list; every `branches_from` names a real file; every file is listed in this map.

### 4.3 Naming problems worth knowing about

- **Spaces or underscores.** TSE 01–07, TNR 01–10, `To The Waves My Heart Is Wed` and the calibration sheets use spaces; everything else uses underscores. Nothing breaks. Leave as is unless C wants it tidy; if so, do it in one commit and update every reference in the bible and Relationships at the same time.
- **Two 04e and two 05e.** Fixed by the `x` prefix on the retired pair (§2.14).
- **Title clashes**, harmless in filenames but the EPUB contents should show the number too: *Remarks* (10f, 09f2x); *By Return* (10h, x05e); *Cleared* (11g, 08e); *Joint and Several* (13i, 06e); *Account Stated* (18i, 18ib); *Account Rendered* (19g2, and the series title).
- **The bible's 11m2/11m3 titles** are swapped relative to the files (§2.22). Fix the bible.

### 4.4 Markdown for EPUB

The same checks as the modern AU, plus a few of this project's own:

- Heading levels: `# Title`, then section breaks. Some installments use `---` between POV sections.
- Found documents: letters (with C's blank lines between sign-off lines), minutes, Hester's documents, the depositor's form, cables, Pearl's blue-book entries, the FF mailing-list posts, FF 14's textbook format, 09k's reviews and interviews. They need a little CSS.
- *Waves* is nine chapters in one file; the build should split it at its chapter headings.
- Front matter must not leak into the book.

### 4.5 Rulings: where they go

C's rulings are in Claude's notes for this Project, not in the files, and a Claude Code session can't see those notes. They go into the folder as one `00-Rulings x.md` per line folder, with anything that holds across lines lifted into the Writing Rules or the bible.

| Notes file | Covers | Goes to |
|---|---|---|
| common-interest | TCI | `tci/` |
| drawn-from-life | DFL and DFLN; the Jean-has-a-doctorate canon ruling | split between `dfl/` and `dfln/`; the canon ruling to the bible |
| spilsbury-au | TNR 01–20; TFL; AER; the Nicholson-bill discussion that became ACR a and b; cross-line canon (why Reggie left the Labs, Reggie reading people) | split between `tnr/`, `tfl/`, `aer/`, `acr-a-frank-chooses/`, `acr-b-bleak/`; cross-line canon to the bible |
| account-rendered | ACR b, d, e, f, g, h, i (the largest notes file, near its size limit) | split by line letter into those seven folders |
| acr-j-line | j | `acr-j-frances/` |
| acr-k-line | k and FF | split between `acr-k-charles/` and `ff-fellow-feeling/` |
| acr-m-line | m | `acr-m-marilyn/` |
| series-canon | Reggie and Pascual's politics and views, across lines | bible |
| preferences (Project) | C's drafting conventions | `CLAUDE.md` |
| branching-fics (account) | C's collection and EPUB plans | `CLAUDE.md` |

**Gaps.** No notes file for *Waves*, TSE, ACR a or ACR c; whatever was ruled is in spilsbury-au, account-rendered, or only in past chats. The past chats listed in §2.23 also contain rulings given while those files were drafted, which may not all be in the notes. Worth a pass when each chat's files are downloaded.

**Format.** Keep the rulings as they are: one per line, with C's words where she gave them. When a later ruling supersedes an earlier one, say so on the later one.

### 4.6 CLAUDE.md for the folder

What CC should know on every session (and the same skeleton as the modern AU's):

- The Project instructions, word for word: status values; `placement`; sex-scene rules; word counts with md files; no summaries of fiction; file naming; Reggie and Pascual as reasonable senior men; what C loves about their relationship; disagree freely, and stop and talk before writing something major you disagree with.
- C's standing conventions from the preferences notes (blank lines between line-by-line text; frightening or sad pieces in chat only until she asks for the file; no calibration metrics reported).
- Order of authority: rulings, then text, then bible, then this map.
- When adding an installment: update the line file, the rulings file and this map in the same commit.
- Commit per installment or per revision, so revisions can be recovered from history instead of by keeping copies. Commit only files inside this folder.

---

## 5. EPUB: decisions for Claude Code to propose

The approach is the modern AU's: one book per line, built from the line file; a branch book doesn't include its parent line but opens with the "Previously" note; side pieces are marked and skippable. CC should measure the word counts, propose a plan, and wait for C's approval. Leanings are given so there's something to push against.

1. **One book per line, built from the line file.** Long lines get split points marked in the line file.

2. **The "Previously" notes.** First drafts come with the line files. Ones that need particular care:
   - **e and f** remove Marguerite, which changes everything from 1960. Their notes have to say so first.
   - **j and k** have no heart trouble, unlike their parent line i. Say so.
   - **m** descends from a slightly different line ("never said it" to Alec).
   - **DFLN** starts from DFL 01–02, which are in another folder. Its note covers them.
   - **The k endings** change events that 07k–09k assume (§2.20). Their notes depend on C's answer.

3. **The canon books.** *Waves* and TSE are short enough to share a book; TCI is probably one book on its own (25 installments).

4. **The Alec world.** TNR is probably one book, or two split at 10 (*The Correction*, the end of 1956). DFLN as its own book, opening with DFL 01–02 included rather than summarised, since they're short and DFLN can't stand without them. **Lean:** include them.

5. **TNR's order.** 17 and 18 retell 1960–62; 20 is set before 19. Options: (a) numbered order; (b) story order (17, 18, 16, 20, 19). **Lean: (a)**, since 17 and 18 are told as looking back.

6. **g line.** The g book splits at 18: one book for the shared 09g–17g, then 18g as a short ending, and the g2 run as its own book. Within g2, where do Marcia's 21g–23g go? Options: (a) after 24g, as a "Marcia" section; (b) in numbered order after 19g2/20g2; (c) interleaved by date. **Lean: (a).**

7. **j line.** Too long for one book. Lean: split at 19j (the decision to stay in Cambridge), and again at 27j if needed. The Cambridge side pieces as an "Interludes" section after 21j rather than in number order, since they're set 1978–82.

8. **FF.** 01–13 as one book; 14–16 (the far future) either as a final section or a short book of their own.

9. **Takes and endings** (AER, f, k endings). One book per line, a section per take, each opening with its own "Previously". The f takes are short and belong together.

10. **Alternates and retired drafts.** Alternates in an "Alternates" section at the end of their book, labelled with what they're an alternate of. Retired (`x`) files left out, or in an "Outtakes" book shared with the modern AU's.

11. **One script, two folders.** Since the line files, `kind:` values and conventions match, the build script should take a folder as its argument and serve both. Keep it in one place (either folder's `tools/`, or a shared one above both) rather than two copies that drift. It should rebuild only books whose files have changed, and report a word count per book.

12. **Book titles.** Each line needs one. Series titles exist for TSE, TCI, DFL, TNR, TFL, AER and FF. The lettered ACR lines need their own, in the house style: banking terms for a–i, statistics or primate-research terms for j, k and m. CC proposes; C chooses; it goes in the line file as `book_title`.

---

## 6. Settled

**Carried over from the modern AU's decisions (8 December 2026)**, assumed here unless C says otherwise:

- **Location:** a folder inside C's Git-synced Obsidian vault.
- **Folders:** one flat folder per line, each with a line file saying where the line comes from.
- **EPUBs:** for C's own use; branch books don't include the parent line, but open with a "Previously" note.
- **Side pieces:** each lives in its own line's folder, with a `kind:` in front matter; no renames. In the EPUB, C must always be able to tell she's reading one, and be able to skip it.

**Settled for this project:**

- **e line:** 03e–08e (*Overdrawn* … *Cleared*) is canonical. The earlier *Material Facts* and *By Return* are retired as x04e and x05e (C, 8 December 2026).

**Still to decide** (CC proposes, C approves): where the k endings branch from (§2.20); TNR order (§5.5); g2 order (§5.6); j split and the interludes (§5.7); FF's far future (§5.8); book titles (§5.12); whether to tidy spaces and underscores (§4.3).
