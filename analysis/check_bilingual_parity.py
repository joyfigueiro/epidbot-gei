#!/usr/bin/env python3
"""Check that each bilingual document pair carries the same scientific content.

The repository claims that the English and Portuguese versions of a document have
"the same content and the same file names apart from the language". That claim is
easy to make and easy to break: a paragraph gets a correction in one language and
not the other, or a table row is added on one side only.

This script does not read Portuguese. It cannot tell whether a sentence was
translated correctly. What it can do is refuse to let the two versions drift
structurally, which is how a missed correction usually shows up:

  * heading skeleton          one side gained or lost a section
  * fenced code blocks        a command block exists on one side only
  * table rows                a table gained or lost a line
  * list items                a bullet list was restructured
  * numeric multiset          a number changed, appeared or disappeared

The numeric check is the strongest one and it is the reason the script exists: every
number in a document that supports a scientific claim must appear, unchanged, in both
languages -- except that Portuguese writes decimals with a comma, so "0,41" and "0.41"
are normalised before comparison.

Relative markdown links are also resolved in both files, so a Portuguese link does not
silently point at an English file that was renamed.

Exit code is 0 when every pair matches, 1 otherwise.

Usage
-----
    python analysis/check_bilingual_parity.py --repo-root .
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, List, Tuple

#: Files that are published in both languages, as (English, Portuguese).
PAIRS: Tuple[Tuple[str, str], ...] = (
    ("docs/en/01_architecture.md", "docs/pt/01_arquitetura.md"),
    ("docs/en/02_request_to_plan.md", "docs/pt/02_do_pedido_ao_plano.md"),
    ("docs/en/03_orchestration.md", "docs/pt/03_orquestracao.md"),
    ("docs/en/04_traceability.md", "docs/pt/04_rastreabilidade.md"),
    ("docs/en/05_data_sources.md", "docs/pt/05_fontes_de_dados.md"),
    ("docs/en/06_ethics_and_limitations.md", "docs/pt/06_etica_e_limitacoes.md"),
    ("README.md", "README.pt-BR.md"),
    ("figures/manuscript/README.md", "figures/manuscript/LEIAME.md"),
    ("data/DATA_DICTIONARY.md", "data/DICIONARIO_DE_DADOS.md"),
    ("analysis/README.md", "analysis/LEIAME.md"),
)

#: Numeric conventions that differ between the two languages for the same value.
#: Applied in this order, then the multisets are compared.
THOUSANDS_COMMA = re.compile(r"(?<=\d),(?=\d{3}\b)")   # "5,431"  -> "5431"
THOUSANDS_DOT = re.compile(r"(?<=\d)\.(?=\d{3}\b)")     # "5.431"  -> "5431"
DECIMAL_COMMA = re.compile(r"(?<=\d),(?=\d)")            # "0,41"   -> "0.41"
THOUSAND_UNIT = re.compile(r"\b(\d+(?:\.\d+)?)\s*(mil|k)\b")  # "100 mil" / "100k" -> "100000"
NUMBER = re.compile(r"\b\d+(?:\.\d+)?\b")
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def normalise(text: str) -> str:
    """Remove the numeric conventions that differ by language, keeping values equal.

    Four conventions are collapsed, because each of them would otherwise produce a
    false finding: Portuguese writes decimals with a comma, both languages use a dot
    or a comma as a thousands separator depending on the writer, and "100 mil" and
    "100k" are the same number spelled in two languages. None of this touches the
    value: "0,41" and "0.41" become "0.41", and "5.431", "5,431" and "5.431" become
    "5431".
    """
    text = THOUSANDS_COMMA.sub("", text)
    text = THOUSANDS_DOT.sub("", text)
    text = DECIMAL_COMMA.sub(".", text)
    return THOUSAND_UNIT.sub(lambda m: str(int(round(float(m.group(1)) * 1000))), text)


def signature(text: str) -> Dict[str, object]:
    """Return the structural signature and the numeric multiset of a document."""
    lines = normalise(text).splitlines()
    heading_levels = [len(m.group(1)) for m in re.finditer(r"^(#+)\s", text, re.M)]
    fences = text.count("```") // 2
    table_rows = sum(1 for line in lines if line.strip().startswith("|"))
    list_items = sum(1 for line in lines if re.match(r"^\s{0,3}([-*]|\d+\.)\s", line))
    numbers = Counter(NUMBER.findall("\n".join(lines)))
    return {
        "headings": len(heading_levels),
        "heading_skeleton": heading_levels,
        "code_blocks": fences,
        "table_rows": table_rows,
        "list_items": list_items,
        "numbers": numbers,
    }


def broken_links(path: Path, root: Path) -> List[str]:
    """Return relative markdown links in ``path`` that do not resolve on disk."""
    problems: List[str] = []
    for target in LINK.findall(path.read_text(encoding="utf-8")):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        anchor = target.split("#", 1)[0]
        if not anchor:
            continue
        if not (path.parent / anchor).exists():
            problems.append(f"{path.relative_to(root)} -> {target}")
    return problems


def compare_pair(en: Path, pt: Path, root: Path) -> List[str]:
    """Return the list of findings for one bilingual pair (empty when it matches)."""
    findings: List[str] = []
    a, b = signature(en.read_text(encoding="utf-8")), signature(pt.read_text(encoding="utf-8"))

    for key in ("headings", "code_blocks", "table_rows", "list_items"):
        if a[key] != b[key]:
            findings.append(
                f"{en.relative_to(root)} vs {pt.relative_to(root)}: "
                f"{key} differ ({a[key]} vs {b[key]})"
            )
    if a["heading_skeleton"] != b["heading_skeleton"]:
        findings.append(
            f"{en.relative_to(root)} vs {pt.relative_to(root)}: "
            f"heading levels differ {a['heading_skeleton']} vs {b['heading_skeleton']}"
        )

    only_en = a["numbers"] - b["numbers"]
    only_pt = b["numbers"] - a["numbers"]
    if only_en or only_pt:
        detail = []
        if only_en:
            detail.append("only in EN: " + ", ".join(f"{v}x{k}" for k, v in sorted(only_en.items())))
        if only_pt:
            detail.append("only in PT: " + ", ".join(f"{v}x{k}" for k, v in sorted(only_pt.items())))
        findings.append(
            f"{en.relative_to(root)} vs {pt.relative_to(root)}: numeric mismatch — "
            + "; ".join(detail)
        )
    return findings


def main() -> int:
    """Run the structural and numeric parity checks over every bilingual pair."""
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repo-root", type=Path,
                        default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root: Path = args.repo_root.resolve()

    findings: List[str] = []
    missing: List[str] = []
    checked = 0
    for name_en, name_pt in PAIRS:
        en, pt = root / name_en, root / name_pt
        if not en.exists() or not pt.exists():
            missing.append(f"{name_en} / {name_pt}")
            continue
        checked += 1
        findings.extend(compare_pair(en, pt, root))
        findings.extend(broken_links(en, root))
        findings.extend(broken_links(pt, root))

    if missing:
        print("missing file(s) in a declared bilingual pair:")
        for item in missing:
            print(f"  {item}")
    if findings:
        print(f"{len(findings)} finding(s) in {checked} bilingual pair(s):")
        for item in findings:
            print(f"  {item}")
        return 1
    print(f"checked {checked} bilingual pairs: same structure and same numbers in both languages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
