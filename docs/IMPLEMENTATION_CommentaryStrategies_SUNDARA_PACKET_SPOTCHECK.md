# IMPLEMENTATION — CommentaryStrategies Sundara packet + blind spotcheck

_Created: 14-12-2026 · Last updated: 14-12-2026_

_Dr. Mārcis Gasūns_

Companion to
[PLAN_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK_2026-12.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/PLAN_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK_2026-12.md).
Canon: Uprava `docs/GRILL_SUNDARA_GATES_KOSTINA_DEADLINE_02-10-2026.md`.

## W1a — packet ship + H1685 spotcheck + truth-pass (GLM, medium (glm-5.4) — re-tiered back 14-12-2026)

1. Packet: on current `main`, re-run PR #339's reproducibility and parity
   checks (pins, byte-identical rebuild, parity receipt). Green → the PR is
   merge-ready as-is; red → stop and report the exact failing artifact.
2. Spotcheck: draw and execute the H1685 blind sample (133 cards) per canon —
   blind protocol preserved (no packet-content leakage into sampling), verdict
   scored against the recorded apply bar, result recorded with the sample
   seed/manifest so the draw is auditable.
3. Gated tail: only if the bar is met, prepare (and, per canon, apply) the
   `flag_anchor 5.21.19 → v.18` correction in the apply wave's scope; if the
   bar is not met, the handoff ends at the verdict report.
4. CS-F4 truth-pass: rewrite the `.ai_state.md` Next Steps entries that the
   deadline/packet state falsifies (Kostina deadline passed in silence →
   recorded external input; packet PR state; LP-volume clock dead). Facts
   only — no new commitments.

## W1b — PR #336 rebase (DeepSeek, medium)

1. Rebase PR #336 onto current `origin/main`.
2. For each of the seven recorded rulings: verify landed-on-`main` or
   still-owed. Landed → the rebase drops it with a pointer; owed → it lands
   through the rebased PR with its evidence.
3. Close any duplicate/superseded PRs the verification exposes, with pointers
   to the surviving record. Nothing is dropped silently.

## Out of scope for wave 1

Book 7 mapping (CS-F2 external); LP-volume machine phase; Review-API reopen;
any new scholarly verdict beyond executing the canon's gates.
