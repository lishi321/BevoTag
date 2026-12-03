# BevoTag Writing Guide: What the TA Wants

A working guide for every BevoTag report (Prior Art Report, System Design Report, Final Report, and
any resubmission). It combines three sources:

1. **The TA's own comments** (Mugdha Jadhao):
   - Project Definition: 21 inline comments in
     `docs/project-definition/annotated-SP11_Project_Definition.pdf`, her summary in
     `docs/project-definition/TA_Feedback.txt`, and the rubric marks in `docs/project-definition/SP11.doc`.
   - Prior Art Report: 8 inline comments in `docs/prior-art/annotated-main.pdf` and her Canvas
     summary (Nov 16, 2026). The rubric marks are in an `SP11.docx` on Canvas, which this guide has
     not seen yet.
   - System Design Report draft: her comments at a review meeting with the team (notes shared
     Dec 2, 2026). See [How the System Design Report draft was reviewed](#how-the-system-design-report-draft-was-reviewed).
2. **The course rules**: the ECE Writing Style Guide and the memo-style report template in
   `docs/prior-art/resources/`.
3. **What worked** when revising the Prior Art Report against all of the above.

Rules marked **[TA]** come straight from her comments. Rules marked **[Guide]** come from the style
guide or template. Rules marked **[Inferred]** are reasonable readings of her taste. Treat those as
strong defaults, not certainties.

> The Prior Art Report's annotated PDF and course handouts are in the repo. The Project Definition's
> feedback files (`annotated-SP11_Project_Definition.pdf`, `TA_Feedback.txt`, and `SP11.doc`) stay
> local; ask a teammate for copies.

---

## How the Project Definition was graded

| Rubric area | Mark | Her main complaints |
|---|---|---|
| Structure | **Very Poor** | Intro carried design details; conclusion too long |
| Organization | Below Average | Subheadings broke the story; ideas did not flow |
| Content | Below Average | Problem Statement lacked purpose, method, and metrics |
| Visual Aids | Average | Figures good; one table crowded; figure referenced far from its explanation |
| Mechanics, Grammar, Style | Below Average | First person, "must," informal tone, grammar |
| Formatting | Below Average | Citation format wrong throughout |

Most lost points came from **voice, structure, and citations**, not from technical content. Those
are the cheapest points to win back.

## How the Prior Art Report was graded

Her summary: "Good effort on the report. I see a **logical flow and cohesion** issue and a **writing
mechanics** issue in some sections, which are hampering smooth readability."

The fixes from the Project Definition worked: she flagged no first person, no "must," and no
citation format problems. Her 8 comments were all about **flow** and **phrasing**, and 6 of the 8
were on page 1 (memo heading, Introduction, and the first paragraph of the Overview). **Page 1
gets her closest reading.**

| Where | What she marked | Her comment | Rule |
|---|---|---|---|
| SUBJECT line | "…Inertial Fusion, and Item-Tracking Patents That Inform the Design" | "incomplete title" | [Subject line](#subject-line-ta) |
| Introduction | "The team's Project Definition committed to this approach but left…" | "weird phrasing" | [Documents do not act](#documents-do-not-act-ta) |
| End of the Introduction | The document-summary sentences | "this should be in the second paragraph" | [Introduction](#introduction-ta-guide) |
| Overview, paragraph 1 | "…[2], [3], so the location of a bag left in an empty lab at night stops updating." | "add phrase like 'for example' here so no confusion happens" | [Signal examples](#signal-examples-ta) |
| Overview, paragraph 1 | "Customers therefore need a tag that…" after three limitations | "only summarized 2 out of 3 limitations" | [Map problems to solutions](#map-every-problem-to-its-solution-ta) |
| Overview, paragraph 1 | Same sentence | "the flow is a bit choppy… unable to correlate… which of the solution here is for which limitation" | [Map problems to solutions](#map-every-problem-to-its-solution-ta) |
| RADAR review | "RADAR's results inform BevoTag's survey design more than its accuracy targets." | "confusing phrasing" | [Comparisons](#avoid-weird-or-ambiguous-phrasing-ta) |
| DeepFi review | "…and was published in *IEEE Transactions on Vehicular Technology* [8]." | "not a very necessary info needed to mention in the summary" | [Venues stay in the references](#define-every-abbreviation-at-first-use-ta-guide) |

**Flagged on both reports:** flow between ideas, and weird or confusing phrasing. Treat these as her
top two concerns.

## How the System Design Report draft was reviewed

Her summary: the report is "in good shape, but some changes still needed." She read the 47-page
draft of Nov 30 (commit `00d4c52`). Her comments were mostly about **length, layout, and graphics**,
not content. Flow came up for the third report in a row.

| Where | Her comment | Rule |
|---|---|---|
| Whole report | Too many pages; should be **about 40 pages** in total. Ensure no repetition. | [Length](#7-length) |
| Introduction, and in general | Reduce verbosity | [Introduction](#introduction-ta-guide), [Length](#7-length) |
| Pages 2 to 3 (Design Problem) | Reconsider structure to reduce length. "Flow should be better. Limitations should be in a paragraph." | [Lists vs. paragraphs](#numbered-lists-ta-guide-25) |
| Pages 8 and 9 (Tag Hardware, Tag Firmware) | Combine short paragraphs | [Paragraph length](#paragraph-length-ta) |
| Page 11 | Line spacing looks weird and sparse | [Page fill](#page-fill-and-white-space-ta) |
| Figure 1 (block diagram) | "Fingerprints" should not be hyphenated | [Figures](#figures-and-tables-ta-guide-24) |
| Figure 2 (tripod photo) | Too much in the background, and taken from too far away | [Photos](#photos-ta) |
| Figure 3 (analysis plot) | Hard to read; she did not understand the numbers or the way they were presented. Maybe make it bigger. | [Plots](#plots-and-diagrams-ta) |
| Figure captions | Captions can explain a diagram in depth, but if one does, **all** must | [Captions](#captions-ta) |
| Table 5 | Caption needs to be more descriptive | [Captions](#captions-ta) |
| Table 4 cited after Table 5 | A reference to a table many pages back is confusing | [Figures](#figures-and-tables-ta-guide-24) |
| Tables | Keep font size consistent across tables | [Figures](#figures-and-tables-ta-guide-24) |
| Appendix tables | Remove the section signs (§) | [Figures](#figures-and-tables-ta-guide-24) |
| In-text citations | Citation order should not jump around (for example, [6] then [23]) | [In-text citations](#in-text-citations-ta-guide-31) |
| Reference list | Make sure the spacing is correct | [Reference list](#reference-list-ta-guide-32-appendix-a) |
| Wording | "Use a better word than 'heard'" (for APs a radio receives) | [Word choice](#word-choice-ta) |
| Punctuation | "No comma needed" (location not recorded in the notes) | [Formal tone](#formal-tone-ta-guide) |

---

## The 21 rules that matter most

1. **No first person.** Never use *we*, *our*, or *us*, even in the subject line. **[TA]**
2. **Do not use "must."** Say what the design *will* do, or what a successful design achieves. **[TA]**
3. **Write formally.** No idioms, no casual verbs, no contractions. **[TA]** **[Guide]**
4. **Keep the Introduction high-level:** purpose and context in the first paragraph, and the
   summary of the document in a **second paragraph**. No numbers, acronyms, or technical detail. **[TA]**
5. **Keep the Conclusion short:** one paragraph (about 8 to 10 lines) that summarizes and says what
   comes next. **[TA]**
6. **Tell a story.** Do not chop a short section into one-paragraph subheadings. **[TA]**
7. **Spell out every abbreviation at first use**, including well-known ones like GPS. **[TA]**
8. **Cite as plain `[n]`.** Never `[1, Sec. I]` or `[3, Table 4]`. **[TA]**
9. **Back every claim** with a citation, and do not invent categories ("the three existing
   approaches") that no source supports. **[TA]**
10. **Be literally precise** about what the device does. **[TA]**
11. **Use a numbered list** for steps, measures, functions, or decisions when the text announces a
    count ("four changes," "five measures"). **But write a short set of problems or limitations as a
    paragraph** ("First, … Second, … Third, …") so the argument flows. **[TA]**
12. **Place each figure or table right after the paragraph that introduces it**, and do not crowd
    tables. **[TA]** **[Guide]**
13. **Map every problem to its solution.** If a paragraph lists three limitations, the "therefore"
    sentence answers all three, in the same order. **[TA]**
14. **People act; documents do not.** Not "the Project Definition committed to…," but "in the
    Project Definition, the team chose…" **[TA]**
15. **Signal examples** with "for example" or "such as," so a scenario is not read as a claim. **[TA]**
16. **Keep publication details out of the text.** Journal names, venues, and author lists belong in
    the reference list. **[TA]**
17. **Stay near the page target.** The System Design Report should be about 40 pages in total,
    references and appendixes included. Cut repetition and wordiness before content. **[TA]**
18. **No short, choppy paragraphs.** Merge a paragraph of two or three lines into a neighbor on the
    same topic. **[TA]**
19. **Make every graphic readable on its own.** Crop photos to the subject, explain every number in
    a plot, and make figures large enough to read. **[TA]**
20. **Treat all captions alike.** If one figure caption explains its diagram, every figure caption
    does, in the same form. Table titles say what the table measures. **[TA]**
21. **Cite in order.** Do not re-cite an early source deep in the report unless the point needs it,
    so the numbers a reader meets mostly increase. **[TA]**

---

## 1. Voice and tone

### No first person [TA]
She wrote "dont use first person" on page 1. That covers *we, our, us, ours* everywhere: body,
headings, table text, and the memo **SUBJECT** line.

| Instead of | Write |
|---|---|
| We searched IEEE Xplore… | The team searched IEEE Xplore… |
| Our tag will capture… | BevoTag will capture… / The tag will capture… |
| We therefore decided to… | The team therefore decided to… |
| …that matter to us. | …that matter to BevoTag. |
| We have revised our survey protocol… | The team has revised the survey protocol… |
| …Patents That Inform Our Design | …Patents That Inform the Design |

Use "the team," "BevoTag," "the design," or occasional passive voice. Vary them so no single phrase
repeats in every sentence.

### Avoid "must" [TA]
She flagged "must" ("We discussed in WC about 'must' usage here"). It reads as commanding.

| Instead of | Write |
|---|---|
| BevoTag must locate an item to… | A successful design will identify… |
| Any design must measure, transmit… | BevoTag addresses this need by… |
| …the baseline every design must beat | …the baseline for every later design |
| …a survey must cover several orientations | …a survey needs to cover several orientations |

### Formal tone [TA] [Guide]
- No idioms or slang: *earn its place*, *open field*, *heavy to compute*, *seven-hour struggle*.
  Write *computationally expensive*, *narrowed to two candidates*, and so on.
- No contractions (*don't, it's*). **[Guide 4.2]**
- *based on* only after *to be*; otherwise *on the basis of* or *that relies on*. **[Guide 4.5]**
- Use *while* only for time; otherwise *whereas* or *although*. **[Guide 4.5]**
- *Data* is plural. Use *toward*, not *towards*. **[Guide 4.5]**
- Use the series (Oxford) comma. **[Guide 4.1]**
- Spell out numbers up to ten; use numerals above ten and with units (5 m, 10 s). **[Guide 4.3]**
- Tense: past for what the team did, future for what it will do, present for facts and for what
  the document says. **[Guide 4.4]**
- Do not add commas she does not need. On the System Design Report draft she marked one as "No
  comma needed." A likely example from page 1: "presents the design that the team will build**,**
  and the plan for building it." Do not put a comma before "and" when it joins two objects rather
  than two clauses. **[TA]**

### Word choice [TA]
She asked for "a better word than 'heard'" for Wi-Fi signals that a radio receives. People hear;
radios **detect** or **receive**.

| Instead of | Write |
|---|---|
| APs heard per scan | APs detected per scan |
| The logger hears many radios | The logger detects many radios |
| Heard from Level 2 | Detected from Level 2 |

Watch for other words that make a device sound human (*sees*, *knows*, *wants*, *listens*).

---

## 2. Structure

### Introduction [TA] [Guide]
Her comments: "dont [put] many technical details for introductory para"; "try to consolidate these
two statements into one … further details mention in the next sections"; the second paragraph
"does not belong there"; and "a summary of [the] document … is expected in this section."

On the Prior Art Report, which put everything in one paragraph, she marked the document-summary
sentences at the end: "this should be in the second paragraph."

**Template (two short paragraphs):**
1. **Paragraph 1, purpose and context:** what this document does, one sentence on what BevoTag is,
   and where the project stands.
2. **Paragraph 2, summary of the document:** the essential idea of each section, not just a list of
   headings.

The whole Introduction stays short. Together the two paragraphs should be about the length of the
old single paragraph. (Her comment is a short marginal note, so "second paragraph" is read here as
"split the summary into its own paragraph." If a later comment disagrees, follow the later one.)

**Do not put in the Introduction:** statistics, acronyms (CSI, RSSI, IMU), citations, requirements,
team roles, or design details. Save them for the body.

### Problem Statement / Overview section [TA]
She wanted it to:
- introduce BevoTag,
- state its purpose and motivation,
- summarize the method, and
- outline the metrics or functionality that define success.

She also said "there is not a need for these subheadings… present these paragraphs in a cohesive
flow… like you are telling a story about your design's development." A section of two or three
paragraphs should have **no subheadings**. A good order is **need, approach, targets**.

### Map every problem to its solution [TA]
The Prior Art Overview listed three limitations of existing trackers (GPS fails indoors, consumer
tags need a nearby phone, and signal-strength positioning errs by 1 to 5 m). The next sentence
("Customers therefore need a tag that reports its own location… without a passing phone and without
new infrastructure…") answered only two, and one of them (new infrastructure) was not on the list.
She wrote that she was "unable to correlate correctly which of the solution here is for which
limitation."

- When a paragraph lists problems, the conclusion of that paragraph answers **each one**, in the
  **same order**, with matching words.
- Do not bring in a new requirement in the "therefore" sentence. Introduce it as a problem first.
- Count both sides before submitting: three limitations, then three needs.

Example: *Customers therefore need a tag that works indoors, reports its own location without a
nearby phone, and identifies the correct room.*

### Subheadings [TA] [Guide]
- Use them only where a section is long enough to need navigation (for example, one per reviewed
  paper or patent).
- At any level, use **at least two** subheadings or none.
- Put an **introductory paragraph** between a heading and its first subheading.
- Heading styles: **FIRST LEVEL BOLD CAPS**, **Second Level Bold**, ***Third Level Bold Italic***.
  Avoid fourth-level headings.

### Conclusion [TA]
She commented "Too long conclusion. Summarize the details further" on the Project Definition, which
had three paragraphs.
- **One paragraph, about 8 to 10 lines.**
- Restate the purpose, give the main findings in one or two sentences, state what they mean for the
  design, and end with what comes next.
- No new information, few or no numbers, and no repeated list of every result.

### Flow and transitions [TA] [Rubric]
- Open every paragraph with a **topic sentence** that states its main idea.
- **Link paragraphs.** The first sentence of a new subsection should connect to the one before it:
  - "Because DeepFi relied on a laptop card, evidence was also needed that BevoTag's own hardware…"
  - "Whereas Ricoh's patent uses inertial navigation to build a survey, BlackBerry's patent…"
  - "Each study above tested one system in a space of the authors' choosing. In contrast…"
- One idea per paragraph (paragraph unity).
- Vary sentence length. Avoid long chains of clauses joined by "and" and ", so."
- She flagged flow on **all three** reports ("ideas did not flow" on the Project Definition; "logical
  flow and cohesion issue" on the Prior Art Report; "flow should be better" on the System Design
  Report draft). Read each section aloud and check that every sentence follows from the one before
  it.

### Paragraph length [TA]
On the System Design Report draft she asked to "combine short paragraphs" on the hardware and
firmware pages, where several paragraphs were two to four lines long.
- A paragraph of two or three lines is almost always part of a neighbor's idea. Merge it.
- Common culprits: a one-line "Table 5 summarizes the results." (fold it into the paragraph before
  the table); a short paragraph that explains a figure after it appears (move it into the caption or
  the introducing paragraph); a two-line privacy or hosting note (fold it into the paragraph about
  the same subsystem).
- The exceptions are a paragraph that introduces a table or a list, and the Conclusion.

### Page fill and white space [TA]
She called one page's spacing "weird" and "sparse." Large gaps come from layout, not from the
1.5 spacing the style guide requires:
- A float that does not fit leaves the rest of the page empty, or strands a one-line paragraph on a
  page of its own (for example, an appendix intro above a table that moved to the next page). Make
  the table shorter or the intro one line, so they share a page.
- LaTeX prefers to break a page before a heading or a list. With a ragged bottom, that can leave a
  quarter of a page blank. The System Design Report sets `\@secpenalty`, `\@beginparpenalty`, and
  `\@endparpenalty` to 0 to stop this.
- Look at every page of the PDF before submitting. A page that is a third empty in the middle of the
  report looks like an error.

### Subject line [TA]
She marked the Prior Art subject line, "Prior Art Report for BevoTag: Wi-Fi Fingerprinting,
Inertial Fusion, and Item-Tracking Patents That Inform the Design," as an **"incomplete title."**
She did not say what was missing. The likely problem is that it mixes two kinds of items (two
research topics and one kind of patent) and does not say what the report does with them.
- Make the subject a complete title that names the document type, the project, and what the
  document does: for example, *Prior Art Report for BevoTag: Published Research and Patents on Wi-Fi
  and Inertial Indoor Positioning*.
- Keep the items in any list parallel.
- If unsure, ask her before submitting the next report. (This is **[Inferred]**; only "incomplete
  title" is her wording.)

---

## 3. Clarity and precision

### Say exactly what the device does [TA]
She asked of "place an item in the correct room in more than 90% of trials": "What does this
sentence exactly mean? … isn't the tag instead detecting the item?"
- Not this: *place the item in the correct room*
- Write: *identify the room that contains the item*

Before submitting, reread every sentence whose subject is "the tag," "the system," or "BevoTag," and
ask: *Is that literally what it does?*

### Give concrete examples for vague terms [TA]
On "infrastructure we cannot control" she wrote "sounds a bit vague. Give example or more details."
Write: *without new infrastructure such as Bluetooth beacons installed in every room.*

### Signal examples [TA]
In "…update an item's location only when a nearby phone… detects them [2], [3], so the location of
a bag left in an empty lab at night stops updating," she wrote "add phrase like 'for example' here
so no confusion happens in understanding." Without the signal, an illustration reads like a claim
from the cited sources.
- Mark an illustration explicitly: *For example, the location of a bag left in an empty lab at night
  stops updating.*
- Give an example its own sentence instead of attaching it with ", so."

### Documents do not act [TA]
She highlighted "The team's Project Definition committed to this approach but left four questions
open" as **"weird phrasing."** A document cannot commit to something or leave questions open; the
team does.
- Not this: *The Project Definition committed to… / This report decides… / The search answered…*
- Write: *In the Project Definition, the team chose this approach but left four questions open.*
- "This report presents / describes / summarizes" is fine. Those are things a document does.

### Define every abbreviation at first use [TA] [Guide]
She wrote "do not use abbreviations before giving full forms."
- Expand at first use, then use the short form: *channel state information (CSI)*.
- This includes "obvious" ones: *Global Positioning System (GPS)*, *wireless local area network (WLAN)*.
- Avoid unexplained conference acronyms in the text (INFOCOM, WoWMoM). Write "presented in 2000"
  and leave the venue to the reference list.
- **Keep publication details out of the text** [TA]. On "…and was published in *IEEE Transactions
  on Vehicular Technology* [8]" she wrote "not a very necessary info needed to mention in the
  summary." Journal names, conference names, and full author lists belong in the reference list.
  In the text, name the system or the lead author and give the year if it matters.
- After an abbreviation is defined, use it consistently.

### Support every claim [TA]
On "the three existing approaches" she asked: "did you mention the existing approaches before? No
citation too. And are there only three approaches…?"
- Every factual claim about other work needs a citation.
- Do not create neat categories ("three approaches," "the only solution") unless a source supports them.
- Introduce an idea before relying on it.

### Avoid weird or ambiguous phrasing [TA]
She called "system of a…" a "weird phrasing" and marked "locate a tagged item **to within**" as
incorrect grammar. Watch for:
- Dangling "which" that could attach to the wrong noun.
- "The other three" without saying three of what.
- Elliptical clauses ("as BevoTag will to hear…").
- Pronouns ("it," "they," "this") with unclear antecedents.
- **Comparisons with a hidden second half.** She called "RADAR's results inform BevoTag's survey
  design more than its accuracy targets" **"confusing phrasing."** It is unclear whether "its" means
  RADAR's or BevoTag's, and "more than" compares two things the reader has not been told about.
  Write: *RADAR's results are more useful for planning BevoTag's survey than for setting its accuracy
  targets.*

On the Prior Art Report she also marked "weird phrasing" (a document acting) and "confusing
phrasing" (a comparison). Phrasing was flagged on **both** reports, so reread every sentence that
she could stumble on.

---

## 4. Citations and references

### In-text citations [TA] [Guide 3.1]
She marked `[1, Sec. I]` as an **"incorrect way of citation"** and said to fix it "in the entire
document."
- Use **plain `[n]`** only. No `Sec.`, `Table`, or `§` locators inside the brackets.
  (The style guide allows page numbers, `[6, p. 23]`, but plain `[n]` is safest with this TA.)
- Number sources in order of **first citation**: the first source cited is [1].
- Reuse the same number for later citations of the same source.
- **Keep the sequence from jumping** [TA]. On the System Design Report draft she found it odd to
  meet "[6] then [23]." A jump happens whenever a section re-cites an early source next to new ones.
  Before re-citing, ask whether the point needs the source again:
  - If an earlier section already made the claim with a citation, point to that section instead
    ("the options of Section 2.1") or drop the repeated claim.
  - If a general statement is cited only to introduce a source that a later sentence cites for a
    specific result, cite the source only at the specific result.
  - Keep a re-citation when the sentence states a new fact from that source.
- With `thebibliography`, LaTeX numbers entries in the order they are listed, not in the order they
  are cited. After moving or removing citations, reorder the `\bibitem` entries to match the first
  citations (the order of the `\citation` lines in `main.aux`).
- Put the bracket **before** punctuation, with a space before it: `…indoors [1].`
- Cite multiple sources as `[2], [3]`.

### Reference list [TA] [Guide 3.2, Appendix A]
- Heading **REFERENCES** (bold caps), directly after the Conclusion, not forced onto a new page.
- Bracketed numbers **flush left**, text at a tab, single-spaced within an entry, and **exactly one**
  blank line between entries. She asked to "make sure" the reference spacing "is correct." In
  LaTeX, the default labels are right-aligned (" [1]" sits further right than "[10]"), and the list's
  `\parsep` adds to `\itemsep`, so the gap grows past one line. The System Design Report fixes both
  with `\renewcommand{\@biblabel}[1]{[#1]\hfill}` and `\parsep=0pt`.
- Do not let a URL break right after "https:". (`\def\UrlBigBreaks{}` stops it.)
- End every entry with a period.
- Use ***et al.*** for **three or more** authors (the course guide's rule, which overrides the
  newer IEEE rule).
- Omit the issue number (`no.`) for **IEEE Transactions** articles.
- Patents: `J. K. Author, "Title of patent," U.S. Patent x xxx xxx, Abbrev. Month day, year.`
- Web pages: `Org. (year). Title [Online]. Available: URL.`
- Cite journal articles found online as periodicals, not as web pages. A link to a search database
  is not a source.

---

## 5. Lists, tables, and figures

### Numbered lists [TA] [Guide 2.5]
On "We commit to five measures: …" she wrote "the measures can be mentioned in numbered list below."
- If a sentence announces a count ("four ways," "five measures"), follow it with a **numbered list**.
- **Exception: problems and limitations.** On the System Design Report draft, the three limitations
  of existing trackers were a numbered list with bold lead-ins. She wrote "flow should be better.
  Limitations should be in a paragraph." Write them as one paragraph ("First, … Second, …
  Third, …"), followed by a paragraph that answers them in the same order.
- Introduce every list with a lead-in sentence.
- Keep items **parallel** in grammar (all start the same way).
- Indent lists.

### Figures and tables [TA] [Guide 2.4]
- **Mention each one in the text before it appears**, in the paragraph right before it. She was
  confused when a figure was described far from where it appeared.
- **Say what the reader should see** in that mention ("Table 2 summarizes the five patents: the two
  expired patents are free to use…").
- If the graphic lands on a later page, say so ("Table 1 on the next page").
- Table titles go **above** ("Table 1. Title"); figure captions go **below** ("Figure 1. Title").
  Both are bold and centered. The style guide asks for initial caps, but from the System Design
  Report on, the team writes every caption in **sentence case** ("Table 1. Performance
  specifications"), keeping proper nouns and abbreviations such as BevoTag, EER, and IEEE
  capitalized. Use one case for every caption in a report.
- **Do not crowd tables.** She called one table "readability low and crowded" and praised a table
  with more white space ("Better readability here"). Add space between rows and keep cells to two
  or three lines.
- Do not let numbering collide. She confused "four functions" in the text with "four steps" in a
  figure. If two lists of four appear near each other, make the link explicit.
- She liked the figures ("good job on the figure"), so keep the diagrams.
- **Do not refer back to a distant table** [TA]. The System Design Report draft cited Table 4 in a
  paragraph after Table 5, six pages later, and she found it confusing. Restate the value instead
  ("the three APs above −80 dBm that the coverage specification requires").
- **No hyphenated words in graphics** [TA]. She flagged "finger-/prints" split across two lines of a
  block-diagram label. Put the whole word on one line, for example as a label on the arrow.
- **One font size for every table** [TA]. Do not shrink one table (for example, a Gantt chart in
  `\footnotesize`) to make it fit. Shorten its labels, narrow its columns, or tighten its row
  spacing slightly instead.
- **No section signs (§) in tables** [TA]. Under a "Section" column header, write "15.109," not
  "§15.109."

### Captions [TA]
- She said captions may explain a diagram in depth, **but every figure caption must then do the
  same.** The System Design Report uses one form for all figures: a bold title in sentence case,
  then one or two sentences in regular weight that say what the reader should see.
  - *Figure 1. BevoTag system block diagram.* Measurements flow from the tag to the location
    server, which …
- Do not repeat a caption's explanation word for word in the text.
- **Table titles describe the content** [TA]. She called "Results of the EER and Plaza Captures"
  not descriptive enough. Name what was measured: "Signal stability, radios detected, channel state
  information frame rates, and access point floors measured in the EER Level 2 and PMA plaza
  captures."
- **Spell out abbreviations in caption titles** where it reads naturally ("access points," not
  "APs"; "channel state information," not "CSI"), so a reader skimming the tables does not need
  the text. Names of buildings and standards (EER, PMA, IEEE 802.11) stay as they are.

### Photos [TA]
She said the tripod photo had "too much stuff in [the] background" and was taken from "too far
away."
- Crop to the subject. The setup photo now shows only the logger, tripod, cable, and laptop.
- Label the parts the text mentions with callouts, so the reader does not have to search the photo.
- When retaking a photo, stand close and use a plain background.

### Plots and diagrams [TA]
She could not understand the numbers on the analysis plot (labels like "4: -57," an upside-down
y-axis of plan coordinates in feet, and a title made of file names) and suggested a larger figure.
- Every number on a plot needs a legend entry or caption sentence that says what it is and its
  units ("1 = strongest; −48 dBm is the RSSI").
- Drop coordinates that mean nothing to the reader. A floor diagram needs the floor plan and a
  scale bar, not axis ticks in sheet coordinates.
- No file names, scan counters, or debugging titles in a report figure.
- Use the report's font and a true minus sign (−) in figure text.
- Make a detailed figure nearly the full text width.
- Keep the script that draws each figure next to it
  (`docs/system-design-report/figures/make_scan_diagram.py`), so the figure can be redrawn.

---

## 6. Formatting checklist [Guide 2.1 to 2.3, template]

- 12-point Times or Times New Roman.
- 1.5 line spacing; 1-inch margins on all sides.
- Block paragraphs: no indent, one blank line between paragraphs.
- Ragged right (not justified).
- Page numbers centered at the bottom, on every page except page 1.
- Memo heading exactly as in the template: **DATE**, **TO**, **FROM**, **SUBJECT** in bold caps, two
  columns, single-spaced within a field.
  - **DATE** is the due date (for example, November 6, 2026).
  - **TO:** Dr. Haris Vikalo / **Mugdha Jadhao**. Note the spelling: Jadhao, not "Jadao."
  - **SUBJECT** names the document type and topic, in third person.
- No heading alone at the bottom of a page, and no single line of a paragraph alone at the top or
  bottom of a page.
- No decimal section numbers in memo-style reports, **except the System Design Report**, whose
  assignment requires them (1.0, 2.0, 3.1).
- Appendixes: a divider page titled "APPENDIX A — Title," referenced in the text, continuing the
  page numbers.

---

## 7. Length

- Prior Art Report: **6 to 10 pages**, plus extra space for figures, tables, references, and
  appendixes.
- System Design Report: **about 15 to 20 pages** of written text, not counting figures, tables,
  references, and appendixes. **[TA]** She also gave a total: **about 40 pages, everything
  included.** The Nov 30 draft had 47 and she called it too long. The revised report is 39 pages:
  22 of body, 4 of references, and 13 of appendixes (including 5 divider pages).
- Before cutting words, recover wasted space: half-empty pages, intros stranded above tables,
  a reference list forced onto a new page.
- Other reports have their own limits; check each assignment.
- Practical target: **the Conclusion should end no later than page 10 plus the space the tables
  take.** For the Prior Art Report, that meant ending on page 11 with about 0.8 page of tables.
- Easy places to cut: the same fact or decision stated in both the review and the impact or
  analysis section; restated table contents; status sentences repeated in several places.
- Do not cut the parts the rubric checks: search procedures, how each source relates to the
  requirements, and the summaries in the Introduction and Conclusion.

---

## 8. Pre-submission checklist

Search the source (`main.tex`) or the PDF text before every submission.

**Voice**
- [ ] No *we / our / us* anywhere, including the memo subject line and table text
- [ ] No *must*
- [ ] No contractions, idioms, or casual phrasing

**Structure**
- [ ] Introduction: purpose and context in paragraph 1, summary of the document in paragraph 2, with
      no numbers, acronyms, or citations
- [ ] Memo SUBJECT reads as a complete title (document type, project, and what the document does)
- [ ] Every "therefore" or "customers need" sentence answers each problem listed before it, in order
- [ ] No section split into one-paragraph subheadings; at least two subheadings per level
- [ ] An introductory paragraph under every heading that has subheadings
- [ ] Conclusion is one paragraph of about 8 to 10 lines that ends with next steps

**Clarity**
- [ ] Every abbreviation is expanded at first use (search for runs of two or more capital letters)
- [ ] Every claim about other work has a citation
- [ ] Every sentence about what BevoTag "does" is literally true
- [ ] Vague terms have an example, and examples are signaled with "for example" or "such as"
- [ ] No document as the actor ("the Project Definition committed…," "the search decided…")
- [ ] No comparison with an unclear second half or an "its" that could mean two things
- [ ] No journal or conference names in the text; they stay in the references
- [ ] Page 1 reread slowly; it gets her closest reading

**Citations and references**
- [ ] Only plain `[n]` in the text (search for `\cite[`)
- [ ] References numbered in order of first citation
- [ ] Citation numbers in the text mostly increase; no early source re-cited without need
- [ ] *et al.* for three or more authors; no `no.` for IEEE Transactions
- [ ] Reference labels flush left; exactly one blank line between entries

**Lists, tables, and figures**
- [ ] A numbered list wherever the text announces a count, except problems or limitations, which
      stay in a paragraph
- [ ] Each table or figure is introduced in the paragraph right before it, with a sentence on what
      it shows
- [ ] No reference to a table or figure several pages away
- [ ] Tables are spaced and readable, all in the same font size, with no § signs
- [ ] Every caption in sentence case; every figure caption has the same form; every table title
      says what the table measures
- [ ] Photos cropped to the subject; every number in a plot explained; no hyphenated words in
      graphics
- [ ] No "heard" for radios (use "detected" or "received")

**Format and length**
- [ ] Memo heading: due date, "Mugdha Jadhao," third-person subject
- [ ] Page numbers from page 2; 12-point Times; 1.5 spacing; 1-inch margins; ragged right
- [ ] Length within the assignment's page limit (tables and references excluded) and, for the System
      Design Report, about 40 pages in total
- [ ] No paragraph of two or three lines that could join a neighbor
- [ ] Every page checked in the PDF: no page a third empty, no paragraph stranded above a table

**Process** (her summary: "proofread the document for each other")
- [ ] At least one other team member has read the whole document before submission
