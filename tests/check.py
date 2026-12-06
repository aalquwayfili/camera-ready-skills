#!/usr/bin/env python3
"""Repository checks: the skill meets the Agent Skills format limits, the manifests parse, and the lint finds
the problems planted in the fixture paper. Run: python3 tests/check.py"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/camera-ready"


def frontmatter(text):
    assert text.startswith("---\n"), "SKILL.md must start with frontmatter"
    body = text.split("---\n", 2)[1]
    return dict(line.split(": ", 1) for line in body.strip().split("\n"))


def main():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    fm = frontmatter(text)
    assert fm["name"] == SKILL.name, "name must match the folder"
    assert len(fm["name"]) <= 64 and fm["name"] == fm["name"].lower()
    assert 0 < len(fm["description"]) <= 1024, len(fm["description"])
    assert set(fm) <= {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}, set(fm)
    assert text.count("\n") < 500, "SKILL.md must stay under 500 lines"
    for ref in ("references/guides.md", "references/venues.md", "scripts/tex_lint.py"):
        assert ref in text and (SKILL / ref).exists(), ref
    for manifest in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "evals/evals.json"):
        json.loads((ROOT / manifest).read_text(encoding="utf-8"))

    lint = SKILL / "scripts/tex_lint.py"
    subprocess.run([sys.executable, str(lint), "--self-test"], check=True, capture_output=True)
    out = subprocess.run([sys.executable, str(lint), str(ROOT / "evals/fixtures/paper.tex")],
                         check=True, capture_output=True, text=True).stdout
    for planted in ("layout override", "identifying text", "citation used as a noun", "'etc.'", "'obviously'",
                    "sentence starts with a symbol", "\\mid"):
        assert planted in out, f"lint missed: {planted}\n{out}"
    print("all checks passed")


if __name__ == "__main__":
    main()
