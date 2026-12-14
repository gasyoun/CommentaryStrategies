# PLAN — CommentaryStrategies Sundara packet + blind spotcheck (2026-12)

_Created: 14-12-2026 · Last updated: 14-12-2026_

_Dr. Mārcis Gasūns_

Staged by `/ask-batch` (December 2026 window, tranche 2) — see the staging manifest
[ASK_BATCH_STAGING_2026-12.md](https://github.com/gasyoun/Uprava/blob/main/ASK_BATCH_STAGING_2026-12.md)
in Uprava. **Nothing in this plan executes until a queued handoff is launched.**
Prior-art consumed, not rebuilt: the Sundara reviewer packet is built and open
([PR #339](https://github.com/gasyoun/CommentaryStrategies/pull/339): Word +
portal, pins, byte-reproducible artifacts, parity receipt); the governing
grill canon is Uprava `docs/GRILL_SUNDARA_GATES_KOSTINA_DEADLINE_02-10-2026.md`
(12 verdicts, including the H1685 blind spotcheck of 133 cards as the apply
gate and the confirmed `flag_anchor 5.21.19 → v.18` for the apply wave);
December shipped the Rāmāyaṇa per-sarga mapping for books 3–4 and 6 with the
CE sarga frame confirmed for all seven khandas (#348/#349).

## Layer documents

- [ROADMAP_CommentaryStrategies_2026-12.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ROADMAP_CommentaryStrategies_2026-12.md) — waves and gates
- [ARCHITECTURE_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ARCHITECTURE_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK.md) — packet surface, spotcheck gate, external inputs
- [IMPLEMENTATION_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/IMPLEMENTATION_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK.md) — wave steps per handoff
- [VERIFICATION_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/VERIFICATION_CommentaryStrategies_SUNDARA_PACKET_SPOTCHECK.md) — tests, spotcheck acceptance, gates

## Decisions taken

| # | Decision | Source |
|---|---|---|
| CS-F1 | Ship the Sundara packet + execute the H1685 blind spotcheck (133 cards) wave now; Kostina's silence past her 15-10-2026 deadline is recorded as a named external input, not a blocker | MG ruling, interactive tranche-2 R1, 14-12-2026 |
| CS-F2 | Book 7 per-sarga mapping stays blocked on its source input (external); no wave-1 work targets it | `(external-input, not separately ruled)` |
| CS-F3 | PR #336 (record/apply of 7 interactive rulings, 01-12-2026) is rebased onto current `main`; each ruling is verified landed-or-owed, owed items land through the rebase, duplicates close | `(default, not separately ruled)` |
| CS-F4 | The `.ai_state.md` Next Steps queue gets a truth-pass against the grill canon and December state, bundled into wave 1a | `(default, not separately ruled)` |

## Wave 1 (queued handoffs)

| Handoff slug | Model tier | Deliverable |
|---|---|---|
| `commentarystrategies-sundara-packet-spotcheck` | DeepSeek (medium, retiered from GLM at mint 14-12-2026 — GLM lane DEAD) | Packet ship path for PR #339 (reproducibility/parity green, merge-ready) + H1685 blind spotcheck execution against the recorded apply bar + CS-F4 queue truth-pass; apply wave (`flag_anchor` 5.21.19 → v.18) only inside the same handoff's gated tail if the bar is met |
| `commentarystrategies-pr336-rebase` | DeepSeek (medium) | CS-F3: rebase PR #336 onto `origin/main`, land still-owed rulings, close superseded duplicates with pointers |

Later waves (not minted by this batch): the apply wave proper if the spotcheck
bar needs a separate pass; book 7 mapping after its source input arrives
(CS-F2); LP-volume machine phase after votes/answers (grill canon).

## Autonomy contract

- Scope fence: packet + spotcheck + recorded truths. The spotcheck verdict is
  executed against the grill canon's apply bar as written — the executor does
  not move the bar, re-sample blind, or substitute a different gate.
- Stop policy: stop and report when PR #339's artifacts fail reproducibility or
  parity, when the blind sample cannot be drawn per canon, or when votes
  needed for the apply decision are missing past the canon's own default.
  Kostina's silence is input, never a reason to stall the spotcheck itself.
- Ambiguity policy: the grill canon (`GRILL_SUNDARA_GATES_KOSTINA_DEADLINE_02-10-2026.md`)
  governs where this plan and the queue could differ; ambiguity resolves
  toward the recorded verdicts, never toward new scholarly commitments.
- Every wave lands by PR with `python -m pytest` green (repo suite per `CLAUDE.md`).

## Open @DECIDE

None.

_Dr. Mārcis Gasūns_
