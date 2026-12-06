# Sundara 5.1.1–5.1.20 reviewer packet — Word + portal, pins and parity receipt (H8808)

_Created: 06-12-2026 · Last updated: 06-12-2026_

Executor: DeepSeek v4.1 Flash (`openrouter/deepseek/deepseek-v4.1-flash`, opencode) · Handoff: [Uprava H8808](https://github.com/gasyoun/Uprava/blob/main/handoffs/H8808-DeepSeek_CommentaryStrategies_december-sundara-word-review-packet_04.12.26.md) · Package: [IMPLEMENTATION_PORTFOLIO_DECEMBER_2026 § Sundara 20-stanza review packet](https://github.com/gasyoun/Uprava/blob/main/docs/IMPLEMENTATION_PORTFOLIO_DECEMBER_2026.md#sundara-20-stanza-review-packet) · Decisions: [Q61–Q81](https://github.com/gasyoun/Uprava/blob/main/docs/PORTFOLIO_REVIEW_SUNDARA_2026-12-02.md) · Owning contract: [C3 pilot](https://github.com/gasyoun/CommentaryStrategies/blob/main/ramayana-leonov/C3_PILOT_SUNDARA1_20.md).

**Status: ready packet + parity receipt. Nothing in the packet is approved.** Every note keeps its open status; the reviewer gate `{human:leonov,kostina}` is untouched.

## 1. What was delivered

| View | File | Role |
|---|---|---|
| Word packet (reviewer-ready, compact) | [`data/packet/sundara1_pilot_c3_20_packet.docx`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/packet/sundara1_pilot_c3_20_packet.docx) | One 13-row table per stanza: ID, verse, URN, IAST, Leonov's translation, tier 1 (print), tier 2 (digital), placement, change class, proposed variant, sources, per-reviewer status |
| Word build source (diffable) | [`data/packet/sundara1_pilot_c3_20_packet.md`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/packet/sundara1_pilot_c3_20_packet.md) | The same records as Markdown |
| Portal view (read-only) | [`data/packet/sundara1_pilot_c3_20_portal.html`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/packet/sundara1_pilot_c3_20_portal.html) | Same IDs, texts and statuses as DOM tables; no voting surface, no writes |
| Manifest + parity claim | [`data/packet/sundara1_pilot_c3_20_manifest.json`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/packet/sundara1_pilot_c3_20_manifest.json) | Source pins (sha256 + last commit touching each input), counts, reviewer census, per-view record digests, parity and re-derivation receipts |
| Builder | [`scripts/build_sundara_pilot_packet.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_sundara_pilot_packet.py) | `build` (default) · `--check` · `--selftest` · `--verify-upstream CLONE` |

## 2. Pins (both revisions, per the package)

| Input | sha256 | Last commit touching it |
|---|---|---|
| `data/sundara1_pilot_c3_20.json` (canonical pilot artifact, vendored copy) | `61df5b08d87beed09eee58755d50b3ff23b443e6d2ab1ef304ef637a22fe49a0` | see manifest |
| `data/leonov_own_notes.json` (tier-2 source of every digital note) | `c0e2f374e91ae5488f85dd168b28e7998cdc19413137c2849b57444379bf87f8` | see manifest |
| `ramayana-leonov/C0_SPECIMENS_SUNDARA1.md` (source of the inherited print glosses) | see manifest | see manifest |
| `data/apparatus/gate_ledger.json` (reviewer evidence) | see manifest | see manifest |

The exact live values live in the manifest (`pins`), not in this table, so a re-pin never needs a prose edit.

**Upstream check (canonical home, measured 06-12-2026):**

```
$ python3 scripts/build_sundara_pilot_packet.py --verify-upstream ~/Documents/GitHub/Sundara-commentaries
gasyoun/Sundara-commentaries@bdb6dbb10da4 61df5b08d87beed09eee58755d50b3ff23b443e6d2ab1ef304ef637a22fe49a0
  vs local 61df5b08d87beed09eee58755d50b3ff23b443e6d2ab1ef304ef637a22fe49a0 -> IDENTICAL
```

The pilot artifact is byte-identical to its canonical home at `Sundara-commentaries@bdb6dbb`, so the vendored copy is not drifting.

## 3. Parity and controls (Q72, Q75)

`--check` re-reads the **committed** Word and portal artifacts, re-derives the records from the pinned sources and compares every field of all 20 records; `--selftest` proves the comparison itself can fail.

```
$ python3 scripts/build_sundara_pilot_packet.py
records=20 word=20 portal=20 digest=8d548400f57baf87 parity=PASS tier2=20/20

$ python3 scripts/build_sundara_pilot_packet.py --check
PASS: 20 records parity across word/portal/canonical; pins current        (exit 0)

$ python3 scripts/build_sundara_pilot_packet.py --selftest
positive control (unmutated build): PASS
negative control text:   PASS — ['word: sundara1/leonov/comment_1_1 field tier2 differs']
negative control status: PASS — ['word: sundara1/leonov/comment_1_6 field status_kostina differs']
negative control drop:   PASS — ['word: record count 19 != expected 20']
negative control id:     PASS — ['word: missing record sundara1/leonov/comment_1_3']
negative control summary:PASS — ['portal summary: row 4 column 5 differs']
                                                                          (exit 0)
```

**Wired into CI** (`.github/workflows/ci.yml`, job *Review platform contracts*): `--check` and `--selftest` now run on every push, so a hand-edited portal, a stale manifest or a drifted pin turns the job red instead of ageing quietly. `python-docx>=1.1` is installed in that job and added to `requirements.txt`.

Four channels are compared, not one object with three renderings: the canonical JSON, the **docx record tables read back with python-docx**, the **docx at-a-glance table**, the **portal DOM parsed with `html.parser`** (record fields *and* the summary table), and the diffable Markdown build source. The records must match in all four; the summary table is compared cell-by-cell against its own derivation from the records, so the at-a-glance view cannot say something the records do not.

**Attack-tested, not asserted** (independent review pass, 06-12-2026, found the summary table unchecked — fixed and proved):

```
# hand-edited a status cell in the committed portal summary table
$ python3 scripts/build_sundara_pilot_packet.py --check
FAIL portal summary: row 1 column 5 differs                                     (exit 1)

# hand-edited a note text inside the committed docx via python-docx
$ python3 scripts/build_sundara_pilot_packet.py --check
FAIL word: sundara1/leonov/comment_1_1 field tier2 differs                      (exit 1)

# both restored -> exit 0
PASS: 20 records parity across word/portal/canonical; pins current
```

**Independent re-derivation of the content layers** (also in the manifest, recomputed by `--check`):

| Check | Result |
|---|---|
| tier 2 equal to the Leonov/Kostina note verbatim in `data/leonov_own_notes.json` | 20/20 exact, 0 mismatches |
| tier 1 glosses quoted verbatim by `C0_SPECIMENS_SUNDARA1.md` | 6 inherited, 6 found verbatim |
| tier 1 glosses *absent* from C0.2 (i.e. new editorial proposals) | 4 proposed, 4 absent from C0.2 |
| duplicate note IDs in the pilot range | 0 (Q74 satisfied, no duplicate ruling needed) |

## 4. What the packet says about the pilot (Q62, Q63, Q69)

Counts derived in the build, not typed by hand: **20 stanzas · 14 with a digital note · 6 expected gaps** (5.1.4, 5.1.11, 5.1.13, 5.1.14, 5.1.15, 5.1.17 — the verses Leonov/Kostina did not comment on, per C3) **· 10 with a print gloss · 6 inherited from C0.2 · 4 new** (5.1.16, 5.1.18, 5.1.19, 5.1.20).

- **Q62 change classes** are derived, not hardcoded: a print gloss counts as *inherited* only when C0.2 quotes it verbatim; the other four are labelled *editorial change — new short gloss*.
- **Q63 proposed variants:** those four new glosses appear in the "Предлагаемый вариант" row, marked as an editorial proposal whose approval is **not tied to the exact text** — the approval gap is stated on the record, not resolved.
- **Q69 placement:** proposed per note — `печать + цифровой` where both tiers exist (10), `цифровой` where only tier 2 exists (4), `печать` in no case, and the six gaps are labelled as needing no placement. One explicit placement decision per note is still owed by the reviewers; the packet asks for it rather than presuming it.
- **Q70 pending source verification:** the citation layer inside tier-2 notes (Goldman 1984 page references and similar) is **not** checked in this packet. The specific check required is stated: verify each bibliographic reference of the note against the printed edition before approval.
- **Q71:** no wider spot-check decision was pulled into the pilot — the spot-check record was not needed to classify the 20 stanzas, and nothing from it was silently absorbed.

## 5. Reviewer positions (Q66, Q67) — what the evidence actually supports

| Reviewer | Evidence in the pilot range | Position recorded |
|---|---|---|
| Леонов | 26 apparatus-note verdicts (`accept`) across 13 of the 20 verses in [`data/apparatus/gate_ledger.json`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/apparatus/gate_ledger.json), applied 11-07-2026 from `votes/decisions_sarga_1.json` | **open per pilot note**: apparatus-layer evidence is cited on each covered verse, but no vote exists on the pilot tier-2 text itself |
| Костина | **0** verdicts in the gate ledger for 5.1.1–5.1.20 | **open** — no recorded verdict; the gate `{human:leonov,kostina}` stands |

Both reviewers are therefore recorded as *open* on every pilot note, with the apparatus-layer evidence named where it exists and its limits stated. No approval is inferred from authorship (`data/leonov_own_notes.json` carries `editor=kostina` on 442 of 1058 book-wide notes; authorship is not a vote).

## 6. Gates kept in force

- **Reviewer gate** `{human:leonov,kostina}` — untouched; the packet is a proposal plus the evidence needed to decide.
- **Publication gate (Q76–Q79)** — not started. No reader view, no machine-readable release, no citation manifest, no specimen DOI: the packet is not a publication.
- **LP full-volume assembly gate** — untouched; this is 20 stanzas of sarga 1, not a volume.
- **Rights (Q81)** — unchanged; the pilot's parallel layer is Gita Supersite material under the recorded CC BY 4.0 grant (`data/valmiki_PERMISSION.md`), and no new rights claim is made here.

## 7. Design note — why this packet has no self-referential revision

The 68-sarga portal pays for recording its own `repo_revision` and `generated_at` inside the manifest ([the two-commit rule](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/REVIEW_PORTAL_PROVENANCE_CONTRACT.md)). This packet records **no wall-clock timestamp and no repository revision of itself**: its pins are input-file sha256 plus the last commit that touched each input, and its parity object is a digest of the record tuples. Consequences: `--check` is meaningful *at the head* of the commit that contains the artifacts, and no follow-up data-only heal PR is owed.

### 7.1 The docx is byte-reproducible (fix of 06-12-2026)

The v2 branch recorded a deliberate trade: python-docx stamps every zip entry with the current
wall clock, so two builds of identical content differed byte-for-byte; the docx was therefore
verified by **content** (tables read back), never by bytes, and a routine rebuild dirtied the tree.

That trade is now removed. `normalize_docx()` rewrites the zip with a constant DOS epoch
(1980-01-01), the same entry order and the same compression before the manifest is written, so the
Word packet is content-addressed like the other two views:

```
$ python3 scripts/build_sundara_pilot_packet.py >/dev/null
$ shasum -a 256 data/packet/*.docx
45f2d232800614c190b822ba3633c856a896b045cc74418bb4e30c6673508935  data/packet/sundara1_pilot_c3_20_packet.docx
$ python3 scripts/build_sundara_pilot_packet.py >/dev/null
$ shasum -a 256 data/packet/*.docx
45f2d232800614c190b822ba3633c856a896b045cc74418bb4e30c6673508935  data/packet/sundara1_pilot_c3_20_packet.docx
$ git status --short data/packet
(empty)
```

The manifest gains an `artifacts` object — sha256 of all three committed views, the checksums a
reviewer can re-derive — and `--check` now fails when any of them drifts:

```
$ python3 scripts/build_sundara_pilot_packet.py --check
PASS: 20 records parity across word/portal/canonical; pins current
$ printf '\n<!-- tamper -->\n' >> data/packet/sundara1_pilot_c3_20_portal.html
$ python3 scripts/build_sundara_pilot_packet.py --check
FAIL manifest: artifact sundara1_pilot_c3_20_portal.html sha256 stale (rebuild and recommit)   (exit 1)
```

`--selftest` carries the matching control: two independent builds must produce identical docx
bytes, so the determinism claim is a test, not a comment.

| Artifact | sha256 (pinned in the manifest) |
|---|---|
| `sundara1_pilot_c3_20_packet.docx` | `45f2d232…3508935` |
| `sundara1_pilot_c3_20_portal.html` | `088abd4e…2f06861` |
| `sundara1_pilot_c3_20_packet.md` | `e38335f8…9739b85` |

## 8. Risks and open dependencies

- **Reviewer time is the real dependency.** The packet is ready; it cannot close the gate.
- **Citation verification (Q70)** is unperformed by design; the packet marks it per note rather than pretending to have checked.
- **Tier-2 text carries working markers** from the source (e.g. `[Claude.AI — желательно]`, `[термин] (учтено)`). They are reproduced verbatim so the reviewer sees the actual source state; they are not cleaned here, because cleaning would be an unapproved editorial change to reviewer-owned text.
- **The docx is a review artifact, not a typographic master.** The LP print master lives in `data/book/` and has its own pipeline.

## 9. Next review trigger

The packet is re-checked (`--check`) whenever any pinned input moves. The next human act is the reviewers' pass over `data/packet/sundara1_pilot_c3_20_packet.docx`; a verdict admitted under Q66 (named reviewer, exact decision ID, exact text revision) flips one record's status and triggers a rebuild — nothing else.

_Dr. Mārcis Gasūns_
