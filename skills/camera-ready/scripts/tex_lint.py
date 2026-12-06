#!/usr/bin/env python3
"""Flag candidate mechanical slips in LaTeX sources. Usage: tex_lint.py main.tex sections/*.tex
Prints file:line: rule: text. Candidates only: read each line before changing it. Run with --self-test to check the rules."""
import re
import sys

RULES = [
    ("layout override (most venues desk-reject style changes; confirm it is allowed)", re.compile(
        r"\\vspace\*?\{\s*-|\\linespread|\\baselinestretch|\{geometry\}|\\titlespacing"
        r"|\\setlength\{\\(textheight|textwidth|columnsep|parskip|abovecaptionskip|belowcaptionskip|floatsep|textfloatsep|intextsep)\}"
        r"|\\renewcommand\{\\(topfraction|bottomfraction|textfraction|floatpagefraction)\}")),
    ("possible identifying text in a blind submission", re.compile(r"github\.com/|gitlab\.com/|\\section\*?\{Acknowledg", re.I)),
    ("reference needs a non-breaking space", re.compile(r"(Figure|Fig\.|Table|Tab\.|Section|Equation|Eq\.|Appendix) \\ref\{")),
    ("citation used as a noun (use \\citet)", re.compile(r"(^|[.;:]\s+)\\citep\{[^}]*\}\s+(propose|show|report|use|find|introduce|present|argue)")),
    ("'etc.'", re.compile(r"\betc\.")),
    ("'obviously'", re.compile(r"\b[Oo]bviously\b")),
    ("'firstly/lastly'", re.compile(r"\b([Ff]irstly|[Ss]econdly|[Ll]astly)\b")),
    ("repeat the noun once ('Figures 1 and 2')", re.compile(r"(Figure|Table|Section)~?\\ref\{[^}]*\} and \1~?\\ref")),
    ("sentence starts with a symbol", re.compile(r"(^|\. )\$[^$]")),
    ("use \\mid for 'given'", re.compile(r"\$[^$]*[A-Za-z)]\|[A-Za-z(][^$]*\$")),
    ("use \\times or \\cdot, not *", re.compile(r"\$[^$]*\w\s?\*\s?\w[^$]*\$")),
    ("scientific notation, not 1e-3", re.compile(r"\b\d(\.\d+)?e-?\d+\b")),
    ("use \\log, \\min, \\max, \\sin as commands", re.compile(r"\$[^$\\]*\b(log|min|max|sin|cos|exp)\b[^$]*\$")),
    ("straight double quote (use `` and '')", re.compile(r'(?<!\\)"[A-Za-z]')),
    ("contraction", re.compile(r"\b(don't|can't|won't|isn't|doesn't|it's|we're|we've)\b", re.I)),
    ("heavy emphasis (more than one \\emph on a line)", re.compile(r"\\emph\{.*\\emph\{")),
]


def lint(lines):
    out = []
    for n, line in enumerate(lines, 1):
        body = line.split("%", 1)[0] if not line.lstrip().startswith("%") else ""
        for name, rx in RULES:
            if rx.search(body):
                out.append((n, name, body.strip()[:100]))
    return out


def self_test():
    bad = ["\\citep{a} propose a model.", "see Figure \\ref{f} etc.", "\\vspace{-2mm}", "\\renewcommand{\\topfraction}{0.9}",
           "code at https://github.com/someone/repo", "$x$ is small. Firstly we use 1e-3.",
           'a "quote" and $P(A|B)$ don\'t mix', "Figure~\\ref{a} and Figure~\\ref{b}"]
    good = ["\\citet{a} propose a model (Figure~\\ref{f}).", "prior work \\citep{a} shows this.", "\\vspace{2mm}", "Here, $x$ is small, about $10^{-3}$.", "% etc. in a comment"]
    assert all(lint([b]) for b in bad), [b for b in bad if not lint([b])]
    assert not any(lint([g]) for g in good), [lint([g]) for g in good if lint([g])]
    print("self-test passed")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test(); sys.exit()
    hits = 0
    for path in sys.argv[1:]:
        for n, name, text in lint(open(path, encoding="utf-8").read().split("\n")):
            print(f"{path}:{n}: {name}: {text}"); hits += 1
    print(f"{hits} candidate(s)")
