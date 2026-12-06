# G11 — classification uncertainty, and what a reclassification would change

**Status: unresolved, intentionally left unchanged.** This note does not reclassify
anything. It records why the classification cannot be settled from the material available,
and it quantifies the consequences of each possible resolution so that the cost of being
wrong is known in advance.

---

## 1. The observation

`data/usage_by_group.csv` carries twelve rows. One of them is:

| group_id | segment | users_band | active_users | sessions | messages | user_questions | period |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `G11` | `internal_test` | `1-2` | withheld | 1 | 10 | 0 | 2026-09-09 → 2026-09-21 |

Three facts are established by the file: one to two accounts, a single session, ten
messages, **zero recorded user questions**. The fourth fact — that the group is
*internal* — is a label, not an observation. Nothing in this repository establishes that
the account belongs to the project team rather than to an external user who happened to
create a session during the pilot window.

The administrative usage reports do list a group under its own name in that window, but
group names were pseudonymised before publication and the mapping is deliberately not in
the repository. The label therefore cannot be checked here. It could be checked against
the internal key by the corresponding author, and that is what this note asks for.

## 2. Three possible resolutions, and their cost

Every alternative is computed from `data/usage_by_group.csv` alone, so each one can be
re-derived.

| Resolution | What changes | What does not change |
| --- | --- | --- |
| **A. Keep `internal_test`** (status quo) | nothing | — |
| **B. Reclassify as an external context** | the `internal_test` segment falls from 2 groups / 186 sessions / 3,116 messages / 507 questions to **1 group / 185 sessions / 3,106 messages / 507 questions**; that segment's share of platform messages falls from **44.73% to 44.58%**; the count of named internal segments falls from two to one | every prompt-level result (below) |
| **C. Treat as ungrouped / drop the row** | the platform-level totals do not move, because group rows are **not additive**: the twelve rows sum to 906 sessions and 10,937 messages against platform totals of 667 and 6,967, and the difference is double-counting of accounts belonging to more than one group | every prompt-level result |

## 3. What a reclassification cannot touch

`G11` records **zero user questions**. The coded corpus of 186 requests, the eligible set
of 141, the objective distribution, the capability prevalence and co-occurrence, and the
five-context profile are all built from individually coded *prompts*, not from session
counts. A group that contributed no prompt cannot enter any of them.

Consequently, none of the numbers used in Section 4 of the manuscript — 186, 141, 36, 9,
56, 52, 21, 14, 59, 57, 49, 38, 24, 82, 36, 19, 4, 1.61, or the context sizes
33 / 37 / 29 / 17 / 25 — depends on how `G11` is labelled. The worst case of a wrong
label is confined to two descriptive statements: the sentence about twelve groups and its
breakdown by segment, and the internal-versus-external split at the *session* level (which
the manuscript does not report).

## 4. The wider limitation this exposes

The context labels in the coded corpus are *coded labels, not verified institutions* —
the manuscript says so explicitly (Section 4.1). `G11` is the smallest instance of a
general point: group membership is assigned by the deploying teams, and the repository
inherits it without being able to verify it. The mitigation already in force is that no
institutional or geographic attribution is published anywhere, which is why the label can
be wrong without the manuscript being wrong.

## 5. What would settle it

One of: (i) the corresponding author confirms the account's ownership from the internal
key; (ii) the raw session record for 2026-09-09 to 2026-09-21 is inspected to see whether
the content is a test script; (iii) the row is reported with an explicit
`segment = unverified` value rather than `internal_test`. Until one of these happens, the
label stays as it is, and this note records the uncertainty instead of resolving it by
assumption.
