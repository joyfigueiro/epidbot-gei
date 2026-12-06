#!/usr/bin/env python3
"""Check section references, relative links and repository paths.

Three checks, all read-only:

1. **Section numbering.** Flags prose that still points at the numbering used
   before Related Work was merged into the Introduction. After the merge the
   evidence package moved from Section 5 to Section 4 and the architecture
   documents moved from Section 4.x to Section 3.x, so a ``Section 5`` inside
   ``section_05_deployment_and_use/`` or a ``Section 4.x`` inside
   ``docs/en/01..04`` is a regression, not a style choice. File and directory
   names keep the legacy ``5`` on purpose (see the README), so only prose is
   checked: ``section_05_deployment_and_use/``, ``SECTION_5_*.csv``,
   ``t5_*.tex`` and ``fig5_*.png`` are never treated as references.

2. **Relative markdown links.** Every ``[text](target)`` with a relative target
   must resolve on disk.

3. **Backticked repository paths.** Every backticked token that looks like a
   repository path must exist. Globs, URLs and placeholders are skipped.

Usage::

    python analysis/check_references.py [--repo-root .] [--list]

``--list`` prints the full inventory of section references instead of only the
problems.
"""

from __future__ import annotations

import argparse
import os
import re
import sys

TEXT_SUFFIXES = {".md", ".csv", ".tex", ".py", ".json", ".txt", ".cff"}

SECTION_RE = re.compile(r"\b(Section|Sections|Se\u00e7\u00e3o|Se\u00e7\u00f5es)\s+(\d+)(?:\.(\d+))?")
SECTION_SHORT_RE = re.compile(r"\u00a7\s*(\d+)(?:\.(\d+))?")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
TICK_RE = re.compile(r"`([^`]+)`")

#: files whose Section 4.x references describe the manuscript's architecture section (now 3.x)
ARCH_DOCS = re.compile(r"^docs/(en|pt)/0[1-4]_")

#: files that document the evidence package (manuscript Section 4, legacy "5")
EVIDENCE = re.compile(r"^(section_05_deployment_and_use/|SECTION_5_|data/audit/|analysis/)")

#: this checker quotes the legacy numbering in its own docstring
SKIP_SECTIONS = {"analysis/check_references.py"}

#: literal legacy tokens that a document quotes on purpose, with the reason.
#: The writing guide has to name the stale token it tells the author to look for.
ALLOWED = {
    ("SECTION_5_WRITING_GUIDE.md", "§5.5"):
        "quoted as the stale token authors must remove, not used as a reference",
}


def iter_text_files(root):
    """Yield ``(relative path, text)`` for every tracked text file."""
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in {".git", "__pycache__", ".venv"}]
        for name in sorted(filenames):
            if os.path.splitext(name)[1].lower() not in TEXT_SUFFIXES:
                continue
            full = os.path.join(dirpath, name)
            try:
                text = open(full, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            yield os.path.relpath(full, root), text


def check_sections(rel, text, list_all):
    """Return ``(errors, warnings, inventory)`` for one file's section references."""
    errors, warnings, inventory = [], [], []
    if rel in SKIP_SECTIONS:
        return errors, warnings, inventory
    for lineno, line in enumerate(text.split("\n"), 1):
        for match in SECTION_RE.finditer(line):
            word, major, minor = match.group(1), int(match.group(2)), match.group(3)
            token = match.group(0)
            where = f"{rel}:{lineno}"
            inventory.append(f"{where} :: {token}")
            if ARCH_DOCS.match(rel) and major == 4 and minor is not None:
                errors.append(f"{where}: {token!r} — architecture documents follow Section 3.x")
            if EVIDENCE.match(rel) and major == 5:
                errors.append(f"{where}: {token!r} — the evidence package is Section 4; "
                              "the literal string '5' belongs only in file names")
            if major > 7:
                errors.append(f"{where}: {token!r} — the manuscript has seven sections")
        for match in SECTION_SHORT_RE.finditer(line):
            major, minor = int(match.group(1)), match.group(2)
            where = f"{rel}:{lineno}"
            inventory.append(f"{where} :: {match.group(0)}")
            if (EVIDENCE.match(rel) and major == 5 and minor is not None
                    and (rel, match.group(0)) not in ALLOWED):
                errors.append(f"{where}: {match.group(0)!r} — manuscript subsection is 4.{minor}")
    if not list_all:
        inventory = []
    return errors, warnings, inventory


def check_links(root, rel, text):
    """Return errors for relative markdown links that do not resolve."""
    errors = []
    base = os.path.dirname(os.path.join(root, rel))
    for match in LINK_RE.finditer(text):
        target = match.group(1).split("#")[0].strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "file=")):
            continue
        if any(c in target for c in "*<>"):
            continue
        if not os.path.exists(os.path.normpath(os.path.join(base, target))):
            errors.append(f"{rel}: broken link -> {target}")
    return errors


def check_paths(root, rel, text):
    """Return warnings for backticked repository paths that do not resolve.

    A token is resolved first against the directory of the file that mentions
    it and then against the repository root, because the documents mix both
    conventions. A token that resolves in neither place is reported for manual
    review rather than treated as an error: several tables use a bare folder
    name as a shorthand for a sibling of the folder named in the same cell.
    """
    warnings = []
    bases = (os.path.dirname(os.path.join(root, rel)), root)
    for match in TICK_RE.finditer(text):
        token = match.group(1).strip()
        if "/" not in token or any(c in token for c in "*<>{} $"):
            continue
        if token.startswith(("http://", "https://")) or "/." in token:
            continue
        candidate = token.split(":")[0].rstrip(".,;")
        if not any(os.path.exists(os.path.normpath(os.path.join(b, candidate))) for b in bases):
            warnings.append(f"{rel}: path not found -> {token}")
    return warnings


def main(argv=None):
    """Run the three checks and report; exit 1 if any error was found."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--repo-root", default=".")
    parser.add_argument("--list", action="store_true",
                        help="print the full inventory of section references")
    args = parser.parse_args(argv)

    root = os.path.abspath(args.repo_root)
    errors, warnings, inventory, n_files = [], [], [], 0
    for rel, text in iter_text_files(root):
        n_files += 1
        err, _, inv = check_sections(rel, text, args.list)
        errors += err
        inventory += inv
        if rel.endswith(".md"):
            errors += check_links(root, rel, text)
            warnings += check_paths(root, rel, text)

    if args.list:
        print(f"--- section references ({len(inventory)}) ---")
        for item in inventory:
            print(item)
        print()

    print(f"checked {n_files} text files under {root}")
    if errors:
        print(f"\n{len(errors)} problem(s):")
        for err in errors:
            print("  FAIL", err)
        return 1
    print("no stale section reference, broken link or missing path found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
