# Sundara packet receipts + H1685 blind spotcheck — H9008 (25-12-2026)

_Created: 25-12-2026 · Last updated: 25-12-2026_

_Dr. Mārcis Gasūns_

Wave W1a of
[PLAN_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK_2026-12.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/PLAN_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK_2026-12.md).
Canon: Uprava `docs/GRILL_SUNDARA_GATES_KOSTINA_DEADLINE_02-10-2026.md` (12 verdicts).
Executed on `main` `3385c1b975dfddaf9fd90a34849b515c35d39d4c` (macOS, Python 3.13.15, python-docx 1.2.0).

## Verdict in one table

| Step | Result | Evidence |
|---|---|---|
| Packet PR #339 — parity receipt | **GREEN** | `--check` → `PASS: 20 records parity across word/portal/canonical; pins current`; `--selftest` PASS |
| Packet — byte-identical rebuild | **RED as found → GREEN after the fix** | pre-fix macOS rebuild of the docx `af8c449a…` ≠ committed `27dfbd14…`; after pinning the zip host byte the rebuild equals the committed bytes, `git diff` empty |
| H1685 blind draw (133 cards) | **REPRODUCED** | seed 1685 → 133/133 ids, same order as the committed sheet |
| Spotcheck vs apply bar (Wilson LB ≥ 0.80) | **NOT ASSESSABLE — 0/133 verdicts on record** | 9/9 strata read 0.000; gate closed; 1889 cards stay with the human |
| Apply tail (`flag_anchor 5.21.19 → v.18`) | **NOT EXECUTED** — bar not met | `gate_ledger.json` unchanged: 126 entries, last applied = Леонов, sarga 1, 11-07-2026 |
| `.ai_state.md` queue truth-pass | done in this PR | deadline framing corrected, packet state and vote census recorded |

**Named external input:** Kostina's silence. Deadline 15-10-2026 passed with no answer in any
channel (issue №57 carries only the agent's comments of 10-07 and 02-08; `votes/submissions/` is
empty). Recorded as an input — not consent, not refusal, not a reason to stall the spotcheck.

## 1. Packet (PR #339, merged 23-12-2026 as `455c8bb`)

Committed artifacts and a post-fix rebuild on this box are byte-identical:

| File | sha256 |
|---|---|
| `data/packet/sundara1_pilot_c3_20_packet.docx` | `27dfbd1467aad6d50dc43d67b2515d96028282d5f102961608f812896c3a5a9e` |
| `data/packet/sundara1_pilot_c3_20_packet.md` | `9c3731c411f6b233f485dc451d8b43fe0717ab83f6dfe3bc9e1d760bb81acfa2` |
| `data/packet/sundara1_pilot_c3_20_portal.html` | `90e41f1c5d9e699fa18cb92f4e20d22749006291fdc7111d282d110562a7dd65` |
| `data/packet/sundara1_pilot_c3_20_manifest.json` | `3d225bbcaa9442d745285daae7ea14afb1eb2cf3b01ed59de6680172ea869698` |

Records digest `18c2f9479ee0c6e7` (canonical = Word = portal). Nothing in the packet is approved:
gate `{human:leonov,kostina}` stands, Kostina has 0 verdicts on the pilot.

### What was red

A plain rebuild on current `main` did not reproduce the committed docx: `af8c449a98c6…` vs
`27dfbd14…` (and therefore the manifest's checksum line). Two builds on one box agreed with each
other, so the builder's own determinism control stayed green and could not see it.

Root cause, proven byte for byte: all 17 zip members are identical (same CRCs, same compressed
sizes); the files differ in exactly **17 bytes**, the "version made by" host field of each central
directory entry. `zipfile.ZipInfo` defaults that field to 0 on Windows and 3 elsewhere, so a
Windows-built artifact (PR #364) and a macOS/Linux rebuild of identical content can never share a
hash. Flipping those 17 bytes of the macOS build from 3 to 0 yields the committed hash exactly.

### Fix (builder only — no committed artifact changes)

- `normalize_docx()` pins `zi.create_system = 0` (the value the committed packet already carries).
- `--selftest` gains `control host byte (zip create_system)`, which is platform-independent and
  fails off Windows without the pin (negative evidence: the pre-fix macOS build reads `hosts=[3]`).

Not added, deliberately: a rebuild-vs-committed byte check under `--check`. The docx embeds the
`git_rev` of each pinned input, so any commit touching one of the five inputs changes a rebuild's
bytes even with unchanged content — such a gate would redden unrelated apparatus PRs.

## 2. H1685 blind spotcheck (133 cards)

**Draw.** Re-derived in memory from `ledger_final.json` (1889 verdicts) with the builder's own
`SEED = 1685`, strata A–I and `derived_n`: **133 = 16 × 8 + 5**, stratum I censused in full. The
result matches the ids of the committed standardized sheet
(`csl-pyutil/0.23.0`), in order: `draw_reproduced_from_seed: true`.
Manifest: [data/analysis/h1685_adjudication/spotcheck_manifest.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/h1685_adjudication/spotcheck_manifest.json),
re-runnable with `python scripts/h1685_spotcheck_manifest.py` (never writes the sheet; CI job
"Review platform contracts" runs it as a standing guard — exit 1 on draw drift, then a
`git diff --exit-code` on the manifest).
Inputs: sheet `e76ea72e…`, ledger `3e2bbc8f…`, evidence `976f1850…`.

**Blind protocol preserved.** The sampler reads only the ledger; the Sundara packet is not an input,
so no packet content can leak into the draw. The builder does not touch the packet either.

**Votes.** None on record, probed live 25-12-2026: `votes/submissions/` (README only), the h1685
directory, all branches since 02-10, the PR list, the `vote-inbox` tree, the disk (Spotlight and a
bounded `find`), and browser `localStorage` under both sheet keys (0 hits).

**Numeric verdict vs the recorded bar (0.80, Wilson 95 % lower bound per stratum):**

| Stratum | n | correct | Wilson LB | gate | population |
|---|---|---|---|---|---|
| A absence confirmed | 0 | 0 | 0.000 | closed | 173 |
| B variant, both readings located | 0 | 0 | 0.000 | closed | 834 |
| C note kept by rule | 0 | 0 | 0.000 | closed | 637 |
| D opus/accept | 0 | 0 | 0.000 | closed | 89 |
| E opus/reject | 0 | 0 | 0.000 | closed | 38 |
| F opus/edit | 0 | 0 | 0.000 | closed | 39 |
| G opus/park | 0 | 0 | 0.000 | closed | 26 |
| H opus/flag_anchor | 0 | 0 | 0.000 | closed | 48 |
| I orthographic non-difference | 0 | 0 | 0.000 | closed | 5 |

0.000 here is a **missing measurement, not a failed one**. The bar is unmet, so by the handoff's
own fail clause the wave ends at this report: nothing applied, no repair, no anchor moved.

**For the apply wave, as facts (the bar is not moved):**

- Stratum I has 5 cards and is censused; even a clean sweep gives LB 0.566 (n = 16 is the smallest
  clean sample that clears 0.80). By the sheet's own sizing those 5 cards can never pass the gate
  and go to the human in full.
- The live sheet exports a three-way `approve / reject / defer` payload (`items[]`), while
  `h1685_score_spotcheck.py` reads a five-way `reviewer_decisions` map (`accept / edit / reject /
  park / flag_anchor`) keyed by card id. Mapping one onto the other is a protocol ruling, not a
  script default; no adapter was written here.
- Running `build_h1685_spotcheck_sheet.py` bare overwrites the standardized render with its
  pre-H3730 inline template (`e76ea72e…` → `b34d4e06…` in a dry run). It was restored; nothing of
  that rebuild is committed.

## 3. Queue truth-pass (CS-F4)

`.ai_state.md`: Kostina's deadline rewritten from pending to expired-in-silence; the «08-10
голосование» entry replaced by the measured state (0/133, window closed, gate shut); packet state
recorded as merged with green receipts; LP-volume clock recorded as expired and unreplaced. Facts
only — no new commitments.

## 4. Prior art

No `REUSE_MAP.md` or `FINDINGS.md` exists in this repo; Uprava `REUSE_INDEX.md` has no spotcheck,
Wilson-gate or packet-reproducibility asset beyond this repo's own scripts. Consumed, not rebuilt:
`build_sundara_pilot_packet.py` (`--check`, `--selftest`), `build_h1685_spotcheck_sheet.py`
(`SEED`, `STRATA`, `derived_n`), `h1685_score_spotcheck.py` (`wilson_lb`). Rejected: re-emitting the
spotcheck sheet through the bare builder (regresses the H3730 standardized render).

## 5. Left to a human

- Merge this PR (product repo, PR-only) — the repo's `oxalpha-review` gate needs an OxAlpha session
  verdict that an executor cannot self-record.
- MG's blind verdicts on the 133 cards: the only input that can open the apply gate. Until they
  exist the gate stays shut by canon (no decide-by-default).
- A ruling on mapping the live sheet's three-way export onto the scorer's five-way input.

## Delivery

- **Changed:** `scripts/build_sundara_pilot_packet.py` (host-byte pin + control); new
  `scripts/h1685_spotcheck_manifest.py`; new `data/analysis/h1685_adjudication/spotcheck_manifest.json`;
  `.ai_state.md` (truth-pass); this report; `changelog_queue/H9008-sundara-packet-spotcheck.md`.
- **Unchanged:** all four committed packet artifacts; the spotcheck sheet and its ledger/evidence;
  the canon bar and blind protocol; `gate_ledger.json` (nothing applied); book 7 (external);
  Review-API (frozen).
- **Checks:** `build_sundara_pilot_packet.py --check` PASS · `--selftest` PASS · rebuild == committed
  (sha256 table above) · `h1685_spotcheck_manifest.py` → `REPRODUCED`, 0/133 · `python -m pytest` green.
- **Risks:** docx bytes still depend on the python-docx default template (`>=1.1` is unpinned) and on
  the zlib build; the embedded `git_rev` pins make rebuilds sensitive to unrelated-touch commits.
- **Inspect:** the builder diff first, then the sha256 table, then `spotcheck_manifest.json`.
