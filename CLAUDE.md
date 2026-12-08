# CLAUDE.md

Scholarly corpus + Python tooling for comparative study of **commentary strategies** used by Russian academic translators of Sanskrit texts (Mahābhārata, Rāmāyaṇa, Upaniṣads). Deliverables: peer-reviewed articles (`articles/`, `tronsky-XXX/`) and a FAIR/DH corpus — not a server.

## Core pointers

- Org conventions: [`../CLAUDE.md`](https://github.com/gasyoun/github-spine/blob/main/CLAUDE.md)
- Encodings / transcoder traps: [Sanskrit context primer](https://github.com/gasyoun/github-spine/blob/main/SANSKRIT_CONTEXT_PRIMER.md)
- Cold-start briefing: [docs/GEMINI.md](docs/GEMINI.md) · Live queue: [.ai_state.md](.ai_state.md)
- Architecture: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- Danger facts: [Uprava DANGER_FACTS.md](https://github.com/gasyoun/Uprava/blob/main/DANGER_FACTS.md) and [AGENTS.md](AGENTS.md)
- Memory store: [`.claude/projects/CommentaryStrategies/memory/`](.claude/projects/CommentaryStrategies/memory) (index in `MEMORY.md`)
- Issue tracker & labels: `docs/agents/issue-tracker.md`, `docs/agents/triage-labels.md`, `docs/agents/domain.md`

## Irreducible domain hazards & rules

- **Two corpus tiers — do not conflate:**
  - Analytical (full material, 17,863+ annotations): hand-written `*_commentary_analysis.html` at repo root. **Never regenerate or overwrite from data.**
  - Gold sample (300 notes, 6×50, 4 axes): [`data/{translator}_markup_50.json`](data) — machine-readable source of truth.
- **Edit JSON, never generated outputs:** `tei/`, `pages/`, and `visualizations.html` rebuild from `data/`.
- **4-axis gold sample** ([`data/commentary_schema.json`](data/commentary_schema.json)): Topic · Kazansky 2025 (A/B/V/G — **realia go in V, never B**) · Lidova L1–L5 · P/K/D operational note-depth (**not Paribok's term typology** — [docs/AXIS4_KD_DECISION.md](docs/AXIS4_KD_DECISION.md)). Verse addressing: CTS-URN via `scripts/derive_urn.py`.
- **Human review artifacts:** interactive HTML with a decisions export — never Markdown checkbox sheets.
- **Sundarakāṇḍa generators** (Leonov/Kostina): deterministic Python reading verse text from sibling `GitHub/SamudraManthanam/web/corpus_builder/jsonl/` (hardcoded paths). Changing sheet/apply/page mechanics must update [docs/MANUAL.md](docs/MANUAL.md) and the affected role guides (`LEONOV_` / `KOSTINA_` / `GASUNS_SUNDARAKANDA_GUIDE.md`) in the same PR.
- **Web-asset dumps:** `महाभारत_files/` and `Рамаяна…_files/` are `.gitignore`d; the two parent `.html` saved pages **stay tracked** as extractor sources.
- **Reference PDF intake:** inbound scholarly PDFs go through `/reference-pdf-ingest`; scanned pages go through `/sanscritica-ocr` before counting as quotable sources.

## Commands

```sh
python -m pytest
python scripts/validate.py
python scripts/derive_urn.py --check
python scripts/export_tei.py
python scripts/build_pages.py
python scripts/annotate_batch.py kalyanov --limit 5   # needs ANTHROPIC_API_KEY
python scripts/eval_pipeline.py kalyanov --verbose
```

_Dr. Mārcis Gasūns_
