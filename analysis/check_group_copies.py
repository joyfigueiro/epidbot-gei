#!/usr/bin/env python3
"""Check that the three copies of the twelve workspace-group rows still agree.

The same twelve rows live in three files, because three different audiences read
them:

* ``data/usage_by_group.csv`` -- the published table (canonical source).
* ``data/audit/S1_group_characteristics.csv`` -- the audit copy, which suppresses
  per-user cells with the letter ``s`` instead of leaving them blank.
* ``section_04_deployment_and_use/01_deployment_and_user_base/derived/group_activity.csv``
  -- the derived copy that the Section 4 figures read, which adds
  ``share_of_total_pct`` and is sorted by session count.

Keeping three copies is a deliberate trade-off: each has a different shape and
each is read by something. What is not acceptable is letting them drift apart.
That is exactly what happened once: ``messages_per_user`` for ``G08`` was ``4.5``
in the audit copy and ``4.4`` in the derived copy (329 / 74 = 4.446, so ``4.4`` is
correct). Nothing caught it, because nothing compared the copies.

This script compares the seven quantity columns that must be identical in all
three files, for all twelve groups, and exits non-zero on any disagreement. It is
the regression test for that class of error.

Columns compared
----------------
``sessions``, ``messages``, ``user_questions`` (spelled ``questions`` in S1),
``messages_per_session``, ``messages_per_user``, ``users_band``, ``segment``.

``active_users`` is *not* compared directly: the canonical file leaves it blank
for bands with fewer than six accounts as a disclosure control, while the derived
copy carries the band midpoint for plotting. The script checks the weaker but
sufficient property that a value present in the canonical file equals the value in
the derived copy.

Usage
-----
    python check_group_copies.py --repo-root ../..
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Dict, List, Tuple

import pandas as pd

CANONICAL = "data/usage_by_group.csv"
AUDIT = "data/audit/S1_group_characteristics.csv"
DERIVED = "section_04_deployment_and_use/01_deployment_and_user_base/derived/group_activity.csv"

# (canonical column, audit column, derived column)
SHARED: List[Tuple[str, str, str]] = [
    ("segment", "segment", "segment"),
    ("users_band", "users_band", "users_band"),
    ("sessions", "sessions", "sessions"),
    ("messages", "messages", "messages"),
    ("user_questions", "questions", "user_questions"),
    ("messages_per_session", "messages_per_session", "messages_per_session"),
    ("messages_per_user", "messages_per_user", "messages_per_user"),
]

SUPPRESSED_TOKENS = {"", "s", "nan", "None"}


def load(root: Path) -> Dict[str, pd.DataFrame]:
    """Read the three copies, indexed by ``group_id``."""
    out = {}
    for label, rel in (("canonical", CANONICAL), ("audit", AUDIT), ("derived", DERIVED)):
        path = root / rel
        if not path.exists():
            raise FileNotFoundError(f"{rel} missing - cannot check group copies")
        df = pd.read_csv(path, dtype=str, keep_default_na=False)
        df = df.set_index("group_id")
        out[label] = df
    return out


def normalise(value: str) -> str:
    """Make a cell comparable across copies.

    Suppressed cells (blank in one file, ``s`` in another) collapse to the same
    empty token, and numeric strings lose a trailing ``.0`` so that ``14`` and
    ``14.0`` compare equal.
    """
    v = str(value).strip()
    if v in SUPPRESSED_TOKENS:
        return ""
    try:
        f = float(v)
        return str(int(f)) if f == int(f) else str(f)
    except ValueError:
        return v


def main() -> int:
    """Run the comparison and print one line per group and column pair."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-root", default=Path(__file__).resolve().parents[2])
    args = ap.parse_args()
    root = Path(args.repo_root).resolve()

    frames = load(root)
    groups = sorted(set(frames["canonical"].index))
    missing = {g for g in groups if g not in frames["audit"].index or g not in frames["derived"].index}
    if missing:
        print(f"[FAIL] groups present in the canonical file but not in a copy: {sorted(missing)}")
        return 1

    problems = 0
    for g in groups:
        for c_can, c_aud, c_der in SHARED:
            v_can = normalise(frames["canonical"].loc[g, c_can])
            v_aud = normalise(frames["audit"].loc[g, c_aud])
            v_der = normalise(frames["derived"].loc[g, c_der])
            observed = {"canonical": v_can, "audit": v_aud, "derived": v_der}
            # A suppressed cell is allowed to differ from a reported one, but two
            # reported values must agree.
            reported = {v for v in observed.values() if v != ""}
            if len(reported) > 1:
                print(f"[FAIL] {g}.{c_can}: " + ", ".join(f"{k}={v!r}" for k, v in observed.items()))
                problems += 1
        # active_users: the canonical file may suppress it; if it does not, it must match.
        v_can = normalise(frames["canonical"].loc[g, "active_users"])
        v_der = normalise(frames["derived"].loc[g, "active_users"])
        if v_can and v_can != v_der:
            print(f"[FAIL] {g}.active_users: canonical={v_can!r} derived={v_der!r}")
            problems += 1

    if problems:
        print(f"\n{problems} disagreement(s) between the three copies. Fix the copies, then re-run.")
        return 1

    print(f"[pass] {len(groups)} groups x {len(SHARED)} shared columns agree across the three copies")
    print(f"[pass] active_users agrees wherever the canonical file reports it")
    print("\nCanonical source: " + CANONICAL)
    print("If the copies disagree, the canonical file wins and the other two are regenerated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
