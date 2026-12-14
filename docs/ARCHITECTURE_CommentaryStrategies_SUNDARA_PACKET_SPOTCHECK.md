# ARCHITECTURE — CommentaryStrategies Sundara packet + blind spotcheck

_Created: 14-12-2026 · Last updated: 14-12-2026_

_Dr. Mārcis Gasūns_

Companion to
[PLAN_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK_2026-12.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/PLAN_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK_2026-12.md).

## Surfaces in scope

- Reviewer packet (PR #339, H8808): Sundara 5.1.1–5.1.20 as Word + portal
  artifacts with pins, byte-reproducible builds, and a parity receipt. The
  ship path is verifying those receipts green on current `main` and making
  the PR merge-ready — not rebuilding the packet.
- Blind spotcheck H1685: 133 cards drawn blind (instead of all 1,889), the
  recorded apply gate from the 02-10-2026 grill (ruling B2 absorbing
  H159/batch-2). The `flag_anchor 5.21.19 → v.18` correction is confirmed by
  MG and applies inside the apply wave the spotcheck gates.
- Rulings ledger PR #336: seven interactive MG rulings recorded 01-12-2026;
  the rebase (CS-F3) lands whatever is still owed and closes duplicates —
  each ruling verified against `main`, never assumed.
- Queue truth (CS-F4): `.ai_state.md` Next Steps still carries pre-deadline
  framing (Kostina deadline, LP-volume clock); the truth-pass aligns it with
  the grill canon and December state.

## Invariants

- The spotcheck stays blind and stays 133: no executor-side re-sampling, no
  bar-moving, no substitution of a cheaper gate (canon discipline).
- Kostina's silence (no answer since 10-07-2026, deadline 15-10-2026 passed)
  is a named external input in every wave artifact — recorded, never treated
  as consent, refusal, or a stall.
- Packet artifacts are byte-reproducible: a rebuild that changes bytes stops
  the wave (parity receipt is the evidence, not a formality).
- Book 7 (CS-F2) and the frozen Review-API are untouched by wave 1.
