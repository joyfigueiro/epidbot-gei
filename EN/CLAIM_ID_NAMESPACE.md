# Claim-ID namespace: why the prefixes are `C3`, `C4` and `C5`

**Decision: the identifiers are kept, not renumbered.** This document explains what they
mean, so that a reader is never left guessing whether `C5.1.1` refers to Section 5.

Portuguese version: [`../PT/NAMESPACE_DE_CLAIMS.md`](../PT/NAMESPACE_DE_CLAIMS.md).

---

## 1. The rule

A claim identifier is a **permanent handle**, not a coordinate. It says *this is the same
claim we have been tracking*, and it must survive the manuscript being reorganised. The
`subsection` column next to it is the coordinate, and that one *is* updated.

| Namespace | Referred to, in the draft where the matrix was created | Refers to, in the final manuscript |
| --- | --- | --- |
| `C3.*` | Section 3 — GEI | **Section 2** — Generalized Epidemic Intelligence |
| `C4.*` | Section 4 — implementation | **Section 3** — Implementation: EpidBot |
| `C5.*` | Section 5 — in practice | **Section 4** — Generalized Epidemic Intelligence in Practice |

The prefix is therefore one greater than the current section number. That is confusing
exactly once, and this table is the fix.

## 2. Evidence that the matrix itself is internally consistent

- 46 rows, all in the `C5.*` namespace.
- Every row's `subsection` value is already in the **current** numbering:
  `4.1` (12 rows), `4.2` (12), `4.3` (12), `4.4` (10).
- 35 rows carry `previous_claim_id`, which is the audit trail of earlier identifiers.
  Renumbering the namespace would break that chain: the `previous_claim_id` of a
  renumbered claim would point at an identifier that no longer exists anywhere.

This is why renumbering was rejected. The cost is one explanatory table; the benefit is
that the history of every claim stays legible.

## 3. How to read a claim row

| Column | Meaning |
| --- | --- |
| `claim_id` | permanent handle. `C5.1.1` = region 4.1, claim 1, in the original namespace |
| `subsection` | **current** section number — trust this column for placement |
| `claim` | the statement as it appears (or should appear) in the manuscript |
| `n` / `denominator` | the quantity and what it is a fraction of |
| `evidence_file` | the file that produces the number |
| `script_or_function` | the code that computes it from that file |
| `figure_or_table` | where it surfaces |
| `material_set` | `article_main`, `article_supplementary`, `external_repository`, `complementary_evidence` |
| `status` | see below |
| `notes` | caveats, resolved ambiguities, and the reason a number is what it is |
| `previous_claim_id` | earlier identifier, when the claim was split, merged or renumbered |

### Status vocabulary

| Status | Rows | Meaning |
| --- | --- | --- |
| `VERIFIED` | 32 | the repository reproduces the number |
| `DEFINED` | 6 | the number is defined and reported, but a reporting caveat applies (e.g. "verified accounts" is not a subset of active accounts) |
| `MISSING` | 5 | the manuscript should say the evidence does not exist, and must not imply that it does |
| `UNSUPPORTED` | 2 | a figure was quoted in an earlier draft with nothing behind it (notably the `10,863` tool-call count); do not reinstate it |
| `RESOLVED` | 1 | an ambiguity that is now settled; the note records the resolution |

## 4. What changed, and what did not

- **Did not change:** any identifier, any `previous_claim_id`, and any quantity.
- **Changed:** the narrative documents now cite the current section numbers, and the
  legacy namespace is documented here instead of being silently carried.

## 5. If the section structure changes again

Do not renumber. Add a row to the table in §1 and keep going. The one thing that must be
updated every time is the `subsection` column, because that is the coordinate readers use
to find the sentence in the PDF.
