# VERIFICATION — CommentaryStrategies Sundara packet + blind spotcheck

_Created: 14-12-2026 · Last updated: 14-12-2026_

_Dr. Mārcis Gasūns_

Companion to
[PLAN_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK_2026-12.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/PLAN_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK_2026-12.md).

## Automated checks

- `python -m pytest` (repo suite per `CLAUDE.md`, `pytest.ini`) — green after
  each wave PR; includes the mechanized invariant classes (#345) and the
  BOM/encoding gates.
- W1a packet: byte-reproducible rebuild of the PR #339 artifacts on current
  `main` (hashes equal) and parity receipt green — both recorded with hashes
  in the PR body.
- W1a spotcheck: sample manifest (133 cards, blind draw recorded), verdict
  against the canon's apply bar stated numerically; the draw is reproducible
  from the recorded seed.
- W1b: per-ruling landed/owed table for all seven #336 rulings; rebased PR
  diff contains only still-owed rulings.

## Acceptance

- W1a: packet merge-ready (or a stop report naming the failing artifact);
  spotcheck verdict recorded; queue truth-pass merged. Kostina-silence input
  named in the wave artifacts.
- W1b: #336 resolved — landed, rebased-and-merged, or closed-superseded with
  pointers; zero rulings silently dropped.
- Any stop condition from the autonomy contract produces a report naming the
  blocking evidence, and the wave halts there.
