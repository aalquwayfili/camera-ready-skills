---
name: camera-ready
description: Final pass on a research paper before a co-author or a reviewer reads it, for any named venue (NeurIPS, ICML, ICLR, ACL/EMNLP/NAACL, CVPR, ICCV/ECCV, AAAI, KDD, COLM, TMLR, or another) or none. Checks the story and each section against the advice the best-known writing guides agree on, walks every figure through a short flow, searches for the venue's current rules and dates and checks the paper against them, and lints LaTeX. Use when asked to "check the paper", "is this ready to submit", "is this ready to send", "fix the figures", "make this figure clearer", or "what are the rules for <venue>".
license: MIT
---

# Camera ready

The last pass on a paper. It restates what the best-known guides agree on
(`references/guides.md`) and what the venues require (`references/venues.md`).

## Hard rules

- Report first. Edit the paper only when the user asks, and then only the
  wording.
- Never change, add or remove a claim, a number, a result or a citation.
  List it for the author.
- Never state a venue rule from memory. Give the link and the date you read
  it, or mark it unconfirmed.
- Say what you did not check.

## Flow

0. **Venue and stage.** If the skill was called with words after its name
   (`/camera-ready NeurIPS`), read them as the venue and paper type.
   Otherwise ask which venue and paper type the paper is for, unless the
   user said. Also settle the stage: a submission for review, or the
   camera-ready version of an accepted paper. If the user did not say,
   ask; the two are checked differently (see Two stages). Any venue works, not only the ones in the reference file.
   Then search the web for that venue's official call for papers and
   author guidelines for the current cycle, open them, and write down the
   rules with their links. Use `references/venues.md` as a starting point
   and a list of what to look for; where the live page differs, the live
   page wins, and say what changed. If you cannot reach the web, say so
   and mark every venue rule as unconfirmed. With no venue: run the general
   checks and say that no venue rules were applied.
1. **Story.** Read the paper once and write its one main idea in a sentence.
   If you cannot, that is the first finding.
2. **Sections.** Check each section against the list below. Report each miss
   as `file:line`, what is wrong, the fix.
3. **Figures.** Walk every figure and table through the figure flow.
4. **Venue rules.** Check the paper against the venue block and the shared
   rules below.
5. **Lint.** `python3 scripts/tex_lint.py main.tex sections/*.tex`. Include
   the main file: layout overrides live in the preamble. It finds
   candidates; read each line before changing it.
6. **Tighten.** One paragraph at a time, rewrite it one line shorter. Keep
   every claim, number and citation.
7. **Send.** Run the last list.

## Two stages

- **Submission, for review.** The risk is a desk rejection. Check the page
  limit, the unchanged style file, required sections and forms, and, where
  review is blind, that nothing identifies the authors.
- **Camera-ready, after acceptance.** The paper cannot be desk rejected
  now, but the final version can still be sent back or printed wrong. Read
  the venue's camera-ready instructions and check: the review option of
  the style file is off (no line numbers, no "anonymous" author line);
  names, affiliations and acknowledgments are in; the page limit for the
  final version, which is often one page more; the changes promised to the
  reviewers are made; required statements are kept; the copyright or
  license form and the deadline. Skip the anonymity checks, and ignore
  the lint's "identifying text" hits.

## Report

Hand back one report in this order, and nothing the author has to dig for.

1. **Verdict**, one line: ready, ready after the blocking items, or not
   ready, with the venue, paper type and stage it was checked for.
2. **Blocking**: what would get the paper desk rejected or sink it in
   review; at camera-ready, what would get the final version sent back. Each item: `file:line`, what is wrong, the fix.
3. **Should fix**: story, section and figure problems, in the same form.
4. **Polish**: mechanical slips, grouped by kind, not one line each.
5. **Venue rules applied**: each rule, its link, the date read.
6. **Not checked**: anything you could not verify, and why.

## Story and sections

What at least three of the guides say, in the order a reader meets it.

- **One idea.** The paper is built around one main idea, and a hurried
  reader who does not know the work can say what it is.
- **Contributions.** Stated early and plainly, usually as a short list, with
  what is new set apart from prior work. Each is a claim the paper backs.
- **Story, not history.** The paper follows the result, not the order the
  work was done in.
- **Abstract.** Short and standalone, with the main result in it. No
  citations, no undefined acronyms.
- **Introduction.** One order: the problem, why it matters or is hard, what
  prior work is missing, what you do, how you show it. The main result
  appears here too. No "the rest of this paper is organized as follows".
- **Related work.** Compares and contrasts, and is fair to others. It is
  not a list.
- **Method.** Intuition and a concrete example before the general case.
  Every term and symbol defined before use, one name per thing.
- **Experiments.** Strong, fair baselines. One change at a time, so each
  part's effect is visible. Uncertainty, failures and limits reported.
  Tables and plots made by script.
- **Conclusion.** What was learned and what is left, not a replay.

## What reviewers say sinks papers

From the venues' own reviewer guides: claims without clear evidence;
claims wider than the evidence; an unclear question or contribution; weak or
narrow evaluation; missing statistics; results that cannot be reproduced;
missing or misdescribed related work; undefined key terms.

The same guides say these should not sink a paper: not beating the state of
the art, stated limitations, a simple method, a negative result, a narrow
topic. Do not push the author to hide them.

## Figure flow

Do these in order. Most bad figures skip step 1.

1. **Message.** Write the one sentence the figure must prove. No sentence,
   no figure. Two sentences, two figures.
2. **Need.** If one sentence or a small table says it as well, use that.
3. **Form.** Let the comparison pick the chart: change over an ordered axis
   is a line; amounts across categories are bars from zero; two settings of
   the same things are paired points or a slope. Never two y-axes.
4. **Subject.** Put the reader's reference point in the picture, usually
   your own system or the baseline, so no one asks "compared with what?".
5. **Strip.** Remove what is not data or a needed label: boxes, heavy grids,
   a number on every point, decoration. Do not trust plotting defaults.
6. **Color.** One scheme for the paper, one color per entity in every
   figure. Never color alone: add a label, marker or line style.
7. **Size.** Make it at the printed width, with text near caption size.
8. **Caption.** It stands alone and tells the reader what to notice. It does
   not decode abbreviations: if it must, relabel the figure.
9. **Place.** In the section that cites it, after the first mention. A key
   figure belongs on the first page or two.
10. **Look.** Render the page and look for five seconds. What the eye lands
    on first must be the message. If not, go back to step 3.

A reader should get the main points from the figures and captions alone.
Tables follow the same flow: few columns, plain group headings instead of
footnote marks, and anything a reader will not compare goes to the appendix.

## Rules shared by the top venues

Details and exceptions per venue are in `references/venues.md`. These hold
for the venues listed there; another venue may differ (some count the
appendix inside the page limit), so read its own call.

1. The official style file, unchanged. Altered margins, fonts or spacing
   are a stated desk rejection at most venues.
2. Where there is a page limit it is hard, and figures and tables count
   toward it. Over length is a desk rejection at most venues.
3. The main research tracks are double-blind: no names, acknowledgments or
   identifying links, in the paper or the supplementary.
4. Preprints are allowed, with conditions that differ by venue. Often the
   preprint may not say the paper is under review at the venue.
5. Reviewers need not read the appendix, so the main text stands alone.
6. Authors answer for everything in the paper, including text from an AI
   assistant. An AI system cannot be an author, several venues require a
   statement on its use, and hidden prompt-injection text is banned.
7. No dual submission to another archival venue. Workshop papers are
   usually fine, but some venues count a long peer-reviewed workshop paper
   as a prior publication.
8. Required extras differ: a checklist, a limitations section, an impact
   statement or an AI-use statement. A missing one can be a desk rejection.

## Timing

1. From the venue's own page, write down every date and its time zone:
   abstract or registration, full paper, supplementary, and anything due
   right after submission.
2. Count back from the deadline: last day for format and forms only; two
   days before, text frozen; one week before, the full draft with every
   co-author; two weeks before, all results final.
3. Start the draft before the experiments end. The guides agree that
   writing early shows what is missing.

## Mechanical slips (the lint catches the starred ones)

- One name per thing. Words for zero to ten. No contractions.
- * No "etc.", "obviously", "firstly". * "Figures 1 and 2", not "Figure 1
  and Figure 2". * Light emphasis.
- * A citation is not a noun: `\citet{x} show`, not `\citep{x} show`.
  * Non-breaking space before `\ref`.
- * No sentence starts with a symbol. * `\mid`, `\times`, `10^{-3}`,
  `\log`. No symbol used only once.
- * Two backticks and two apostrophes for quotes in LaTeX, never ".
- * No layout overrides (negative `\vspace`, changed spacing or float
  settings) and * no identifying links or acknowledgments in a blind
  submission.

## Before sending

Venue format and page limit met; required sections and forms present;
anonymous if blind; deadline and time zone checked; someone who has not seen
the work has read it; cross-references resolve; every claim is backed; the
repository holds this version; every co-author has approved.

## Sources

`references/guides.md` lists each guide with its link and what it says, the
points where the guides disagree, and the reviewer guides. The main ones:
Simon Peyton Jones, Jennifer Widom, Stephen Gould, Gopen and Swan, Zachary
Lipton, Jakob Foerster, Neel Nanda, Bill Freeman, Michael Black, Mensh and
Kording, Derek Dreyer, Michael Ernst, and Rougier, Droettboom and Bourne on
figures.
