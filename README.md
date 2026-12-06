# camera-ready-skills

[![check](https://github.com/aalquwayfili/camera-ready-skills/actions/workflows/check.yml/badge.svg)](https://github.com/aalquwayfili/camera-ready-skills/actions/workflows/check.yml)

A last check for your paper before you submit. Read-only, no ai slop.

I made this while getting ready to submit a paper to an ML conference. I kept
prompting claude to edit parts of the paper, and every time it went back to read
the conference's author guidelines again. So I turned that step into a skill.

You tell it which conference you are submitting to. It reads the current
guidelines, checks your paper, and gives you a verdict: ready or not. Then it
lists what is blocking, what should be fixed, and what is just polish.

It doesn't rewrite your paper, and it never changes a claim or a number.

<p align="center">
  <img src="assets/report.png" width="640" alt="The report from a run of the skill on the test paper: a verdict, blocking items with file and line, should-fix items, polish, the venue rules applied with their link, and what was not checked.">
</p>

This is what came back when I ran it on the fake paper in `evals/`.

## Install

Works with any agent that reads the [Agent Skills](https://agentskills.io) format.
Pick one route per agent.

**Claude Code**

```
/plugin marketplace add aalquwayfili/camera-ready-skills
/plugin install camera-ready@camera-ready-skills
```

**Codex**

```bash
codex plugin marketplace add aalquwayfili/camera-ready-skills
codex plugin add camera-ready@camera-ready-skills
```

**GitHub Copilot CLI**

```bash
copilot plugin marketplace add aalquwayfili/camera-ready-skills
copilot plugin install camera-ready@camera-ready-skills
```

**Gemini CLI**

```bash
gemini skills install https://github.com/aalquwayfili/camera-ready-skills.git --path skills/camera-ready
```

**Cursor, OpenCode and any other agent**

```bash
npx skills add aalquwayfili/camera-ready-skills
```

**By hand**

```bash
git clone https://github.com/aalquwayfili/camera-ready-skills
# Claude Code
mkdir -p ~/.claude/skills && cp -r camera-ready-skills/skills/camera-ready ~/.claude/skills/
# Codex, Gemini CLI, Cursor, Copilot
mkdir -p ~/.agents/skills && cp -r camera-ready-skills/skills/camera-ready ~/.agents/skills/
```

## Use

In claude code, call it with the conference after the name:

```
/camera-ready NeurIPS
/camera-ready ACL short paper
/camera-ready ICML, accepted, final version
```

If you installed it as a plugin, the name is `/camera-ready:camera-ready`.
In any other agent, just ask:

```
check this paper for NeurIPS
is this ready to submit to ACL as a short paper?
make figure 3 clearer
what are the rules for CVPR?
```

It works at two points. Before you submit, it looks for what would get the
paper desk rejected. After acceptance, it checks the camera-ready version:
names in, review mode off, the final page limit, the changes you promised.

If you don't name a conference it asks once. It also works for conferences
that are not in the table below: it searches for the official call.

## The rules for ten venues

I got tired of opening ten author-guideline pages, so they are in one file,
`skills/camera-ready/references/venues.md`, with the official link on every
line. The short version:

| Venue (page read) | Main text | Required with the paper | Extra page when accepted |
|---|---|---|---|
| NeurIPS (2026) | 9 pages | Paper checklist | +1 |
| ICML (2027) | 8 pages | Impact statement, AI disclosure | +1 |
| ICLR (2027) | 9 pages | AI use statement | +1 |
| ACL / EMNLP / NAACL via ARR | 8 long, 4 short | Limitations section, Responsible NLP checklist | +1 |
| CVPR (2027) | 8 pages | LLM Usage Statement | not found |
| ECCV (2026) | 14 LNCS pages | none found | +1 |
| ICCV (2025) | 8 pages | see the reference | see the reference |
| AAAI (AAAI-27) | 7 pages, 9 with references | Reproducibility checklist | none free |
| KDD (2027, research track) | 8 pages | none found | +1 |
| COLM (2026) | 9 pages | none found | +1 |
| TMLR | no limit | AI use in a first-page footnote | not applicable |

References don't count toward the limit at any of these (AAAI caps them at
two pages). The file has the rest: what else doesn't count, appendix rules,
anonymity, preprints, AI-use policies and dates.

I checked every line against the official pages on 6 December 2026. They will
go out of date. If you spot a wrong one, please open an issue or a pull
request; `CONTRIBUTING.md` says how.

## What else it checks

- **The story and each section**, against the advice that well-known writing
  guides agree on. The guides and their links are in
  `skills/camera-ready/references/guides.md`.
- **Figures**, with a short list of questions that starts from "what is this
  figure supposed to prove?".
- **Small LaTeX slips**, with a script you can also run on its own:

```bash
python3 skills/camera-ready/scripts/tex_lint.py main.tex sections/*.tex
```

## Does it work?

I tried it four ways on a fake paper with planted problems (`evals/`), each
time with an agent that had never seen the skill:

- As an ACL short paper, it found all ten planted problems.
- With no conference given, it said so and ran only the general checks.
- For a conference outside the table (SIGIR), it read the live call and gave
  each rule with its link.
- Asked about one figure, it started from the message and made up no data.

None of the runs changed a file. `python3 tests/check.py` runs the automatic
checks, and they also run on every push.

What I have not tested: the Copilot and Gemini install commands. They come
from those tools' documentation.

## Credit

The writing advice is not mine. It comes from Simon Peyton Jones, Jennifer
Widom, Stephen Gould, Gopen and Swan, Zachary Lipton, Jakob Foerster, Neel
Nanda, Bill Freeman, Michael Black, Mensh and Kording, Derek Dreyer, Michael
Ernst, Andrej Karpathy, Jason Eisner, Jim Kajiya, and Rougier, Droettboom and
Bourne. Read the originals; the links are in `references/guides.md`.

MIT license.
