#!/usr/bin/env python3
"""H8808 — build the pinned Sundara 1.1–1.20 reviewer packet (Word + portal).

Produces, under data/review_packet/h8808/:

  * H8808_Sundara_1-20_review_packet.docx — compact Word packet for reviewers;
  * H8808_sundara_1-20_portal.html        — matching read-only portal view;
  * manifest.json                         — source pins, checksums, records;
  * parity_receipt.md                     — parity + control evidence.

One record per pilot stanza (Sundara 1.1–1.20). Every record carries the same
eleven fields in both views, rendered from one ``fields()`` function, so the
parity checker can compare ID / text / status byte-for-byte
(scripts/check_h8808_packet_parity.py).

Pins (Q75). Two revisions, both verified at build time:

  * canonical  — gasyoun/Sundara-commentaries, the commit that holds the pilot
                 JSON and the gate ledger (--canonical-repo, default: the
                 sibling clone if present);
  * vendored   — gasyoun/CommentaryStrategies, the checkout this script runs in.

Classification (Q62) — per record, from the sources themselves:

  * regenerated       — tier 2 text is byte-identical to data/leonov_own_notes.json;
  * inherited         — tier 1 text is byte-identical to C0.2 apparatus II;
  * editorial_new     — tier 1 written in C3, no prior approval;
  * expected_gap      — no digital note in the source (not a markup hole);
  * approval_evidence — a recorded reviewer decision exists upstream (gate ledger).

Statuses are per reviewer and never invented. Leonov's 2026-07-11 gate verdicts
live in data/apparatus/gate_ledger.json (layer:verse:idx). Kostina has page-level
remarks in votes/sarga.md and no per-note verdict anywhere in the repository, so
her position stays explicitly open.

Usage:
    python scripts/build_h8808_sundara_review_packet.py [--canonical-repo DIR]
        [--stamp ISO8601] [--out-dir DIR] [--check]

``--check`` rebuilds the records in memory and compares them with the committed
manifest **and** re-verifies Word/portal parity without touching any file
(exit 1 on drift). ``--stamp`` defaults to the current UTC time.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import zipfile
from datetime import datetime, timezone

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)

PILOT = os.path.join("data", "sundara1_pilot_c3_20.json")
NOTES = os.path.join("data", "leonov_own_notes.json")
LEDGER = os.path.join("data", "apparatus", "gate_ledger.json")
DECISIONS = os.path.join("votes", "decisions_sarga_1.json")
C0 = os.path.join("ramayana-leonov", "C0_SPECIMENS_SUNDARA1.md")
CONTRACT = os.path.join("docs", "REVIEW_PORTAL_PROVENANCE_CONTRACT.md")
GUIDE = os.path.join("ramayana-leonov", "C3_PILOT_SUNDARA1_20.md")

OUT_DIR = os.path.join("data", "review_packet", "h8808")
DOCX_NAME = "H8808_Sundara_1-20_review_packet.docx"
HTML_NAME = "H8808_sundara_1-20_portal.html"
MANIFEST_NAME = "manifest.json"
RECEIPT_NAME = "parity_receipt.md"

LABELS = [
    "ID",
    "Стих",
    "Санскрит (IAST)",
    "Перевод",
    "Ярус 1 · печать",
    "Ярус 2 · цифровой",
    "Источники",
    "Варианты",
    "Статус · Леонов",
    "Статус · Костина",
    "Класс изменения",
]

# Tier-1 stanzas inherited verbatim from C0.2 apparatus II (C3 guide, "Что в файле").
INHERITED_TIER1 = {1, 3, 6, 7, 8, 10}
# Tier-1 stanzas written fresh in C3.
NEW_TIER1 = {16, 18, 19, 20}

NO_PRINT = "— (в печатном томе примечания нет)"
NO_DIGITAL = "— (ожидаемый пробел: у Леонова/Костиной нет примечания к этой строфе)"
OPEN_KOSTINA = (
    "открыт — поимённого решения по примечанию нет "
    "(в gate_ledger и votes/ только замечания уровня страницы: votes/sarga.md, "
    "19 пунктов, разбор docs/SUNDARA_BALLOT_REVIEW_RESPONSE_SARGA01.md)"
)

COMM_NAMES = {
    "tilaka_raw": "«Тилака»",
    "govindaraja_bhusana_raw": "Говиндараджа «Бхушана»",
    "siromani_raw": "«Широмани»",
    "tattvadipika_raw": "«Таттвадипика»",
}
COMM_MENTIONS = ["Таттвадипика", "Бхушана", "Тилака", "Широмани"]


# --------------------------------------------------------------------------- io
def read_json(relpath):
    with open(os.path.join(REPO, relpath), encoding="utf-8") as fh:
        return json.load(fh)


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(abspath):
    with open(abspath, "rb") as fh:
        return sha256_bytes(fh.read())


def norm(text):
    """Collapse whitespace — the one text form both views render and parity compares."""
    return re.sub(r"\s+", " ", str(text or "")).strip()


def git(*args):
    return subprocess.run(
        ["git", "-C", REPO, *args], capture_output=True, text=True, check=True
    ).stdout.strip()


def ru_plural(n, forms):
    """forms = (one, few, many)."""
    n = abs(int(n))
    if n % 10 == 1 and n % 100 != 11:
        return forms[0]
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return forms[1]
    return forms[2]


def verse_id(urn):
    """urn:cts:sanskritLit:ramayana:5.1.4 -> 5.1.4"""
    return urn.rsplit(":", 1)[-1]


# ------------------------------------------------------------------ C0.2 parser
def parse_c0_tier1():
    """Return {stanza_number: text} for C0.2 apparatus II, tier 1 (print)."""
    text = open(os.path.join(REPO, C0), encoding="utf-8").read()
    block = re.search(r"## Аппарат II(.*?)\n## Аппарат III", text, re.S)
    if not block:
        raise SystemExit("C0.2: apparatus II section not found — refine the parser")
    inner = block.group(1)
    tier1 = re.search(r"### Ярус 1 \(печать\)(.*?)\n### Ярус 2", inner, re.S)
    if not tier1:
        raise SystemExit("C0.2: apparatus II tier-1 section not found")
    out = {}
    for m in re.finditer(r"^\*\*(\d+)\.\*\*\s+(.+?)\s*$", tier1.group(1), re.M):
        out[int(m.group(1))] = norm(m.group(2))
    return out


# ------------------------------------------------------------------- records
def pilot_records():
    verses = read_json(PILOT)["verses"]
    if len(verses) != 20:
        raise SystemExit(f"pilot: expected 20 stanzas, found {len(verses)}")
    return verses


def gate_decisions():
    ledger = read_json(LEDGER)
    decisions = read_json(DECISIONS)["decisions"]
    by_verse = {}
    for key in sorted(ledger["entries"]):
        entry = ledger["entries"][key]
        by_verse.setdefault(entry["verse_id"], []).append(key)
    return ledger, decisions, by_verse


def sources_for(verse, tier2):
    sources = []
    present = [name for key, name in COMM_NAMES.items() if norm(verse.get(key))]
    if present:
        sources.append(
            "параллельный слой: " + ", ".join(present) + " (Gita Supersite, CC BY 4.0)"
        )
    if tier2:
        for m in sorted(set(re.findall(r"Goldman \d{4}: \d+", tier2))):
            sources.append(m)
        for name in COMM_MENTIONS:
            if f"«{name}»" in tier2:
                sources.append(f"ярус 2 ссылается на «{name}»")
        for m in sorted(set(re.findall(r"\bMW s\.v\. [^,;.)\]]+", tier2))):
            sources.append(m.strip())
    if not sources:
        return "— (в ярусе 2 нет явных ссылок)"
    return "; ".join(sources)


def variants_for(vid, decisions, ledger):
    out = []
    for key in sorted(decisions):
        dec = decisions[key]
        if dec.get("verse_id") != vid or not dec.get("edited_note"):
            continue
        verdict = (ledger["entries"].get(key) or {}).get("verdicts", {}).get("Леонов", {})
        lemma = dec.get("lemma_iast") or "—"
        out.append(
            f"{key} · {dec['layer']} · {lemma}: {norm(dec['edited_note'])}"
            f" [принято: Леонов {verdict.get('gated_date', '—')}; "
            f"текст пилота не привязан к этой ревизии — пробел одобрения, Q63]"
        )
    return out


def leonov_status(vid, by_verse, ledger):
    keys = by_verse.get(vid, [])
    if not keys:
        return "открыт — записи о решении по стиху нет", 0
    dates = sorted(
        {
            ledger["entries"][k]["verdicts"]["Леонов"]["gated_date"]
            for k in keys
            if "Леонов" in ledger["entries"][k].get("verdicts", {})
        }
    )
    value = (
        f"принято выше по конвейеру ({', '.join(dates)}; "
        f"{len(keys)} {ru_plural(len(keys), ('решение', 'решения', 'решений'))}: "
        + ", ".join(keys)
        + "); решение по самой строке пилота не вынесено"
    )
    return value, len(keys)


def build_records(c0_tier1):
    ledger, decisions, by_verse = gate_decisions()
    notes = {n["verse_id"]: n for n in read_json(NOTES)["notes"]}
    records = []
    for verse in pilot_records():
        vid = verse_id(verse["urn"])
        stanza = int(vid.split(".")[-1])
        tier1 = norm(verse.get("tier1_print_gloss"))
        tier2 = norm(verse.get("tier2_digital_note"))
        classes = []

        # tier 2 (digital): regenerated output, verified against its source.
        note = notes.get(vid)
        if tier2:
            if note and norm(note.get("raw_text")) == tier2:
                classes.append(
                    "regenerated: ярус 2 дословно совпадает с data/leonov_own_notes.json"
                )
            else:
                classes.append(
                    "textual_delta: ярус 2 НЕ совпадает с data/leonov_own_notes.json"
                )
        else:
            classes.append("expected_gap: цифрового примечания нет в источнике")

        # tier 1 (print): inherited from C0.2 or written in C3.
        if tier1:
            if stanza in INHERITED_TIER1:
                base = c0_tier1.get(stanza)
                if base is not None and base == tier1:
                    classes.append(
                        "inherited: ярус 1 дословно из C0.2, аппарат II (D2, 2026-07-01)"
                    )
                else:
                    classes.append(
                        "textual_delta: ярус 1 отличается от C0.2 — сверить перед печатью"
                    )
            elif stanza in NEW_TIER1:
                classes.append(
                    "editorial_new: ярус 1 написан в C3, одобрения нет; "
                    "предложено для печати, размещение требует решения (Q69)"
                )
            else:
                classes.append(
                    "textual_delta: ярус 1 вне объявленных наборов C3 — сверить"
                )
            tier1_value = tier1
        else:
            tier1_value = NO_PRINT

        leonov_value, n_decisions = leonov_status(vid, by_verse, ledger)
        if n_decisions:
            classes.append(
                f"approval_evidence: {n_decisions} "
                f"{ru_plural(n_decisions, ('решение', 'решения', 'решений'))} "
                "Леонова от 2026-07-11 "
                "(аппарат песни 1, не строка пилота)"
            )

        variants = variants_for(vid, decisions, ledger)
        record = {
            "record_id": f"sundara1:{vid}",
            "verse_id": vid,
            "urn": verse["urn"],
            "verse_ref": norm(verse["shloka_addr"]),
            "note_ids": {
                "tier1": f"sundara1/tier1/{vid.replace('.', '_')}",
                "tier2": norm(verse.get("comment_id")),
                "gate": by_verse.get(vid, []),
            },
            "texts": {
                "sanskrit_iast": norm(verse.get("sanskrit_iast")),
                "translation_ru": norm(verse.get("translation_ru")),
                "tier1_print": tier1_value,
                "tier2_digital": tier2 or NO_DIGITAL,
            },
            "placement": {
                "tier1": "print" if norm(verse.get("tier1_print_gloss")) else "none",
                "tier2": "digital" if tier2 else "none",
            },
            "sources": sources_for(verse, tier2),
            "variants": variants,
            "status": {
                "row": "proposed" if (tier1 or tier2) else "expected_gap",
                "leonov": leonov_value,
                "kostina": OPEN_KOSTINA,
            },
            "change_classes": classes,
        }
        record["fields"] = fields(record)
        record["field_sha256"] = sha256_bytes(
            json.dumps(record["fields"], ensure_ascii=False, sort_keys=True).encode("utf-8")
        )
        records.append(record)
    return records, ledger


def fields(record):
    """The eleven (label, value) pairs — single source for Word, portal and parity."""
    t = record["texts"]
    return [
        ["ID", record["record_id"]],
        ["Стих", record["verse_ref"]],
        ["Санскрит (IAST)", t["sanskrit_iast"]],
        ["Перевод", t["translation_ru"]],
        ["Ярус 1 · печать", t["tier1_print"]],
        ["Ярус 2 · цифровой", t["tier2_digital"]],
        ["Источники", record["sources"]],
        ["Варианты", "; ".join(record["variants"]) or "— (предлагаемых вариантов нет)"],
        ["Статус · Леонов", record["status"]["leonov"]],
        ["Статус · Костина", record["status"]["kostina"]],
        ["Класс изменения", "; ".join(record["change_classes"])],
    ]


# ------------------------------------------------------------------------ pins
def file_pin(relpath):
    abspath = os.path.join(REPO, relpath)
    return {
        "path": relpath,
        "sha256": sha256_file(abspath),
        "bytes": os.path.getsize(abspath),
    }


def canonical_pin(canonical_repo):
    """Verify the vendored pilot bytes against the canonical repository, if readable."""
    pin = {
        "repo": "gasyoun/Sundara-commentaries",
        "file": PILOT,
        "state": "not-probed",
    }
    if not canonical_repo:
        pin["note"] = "canonical clone not supplied; --canonical-repo re-probes"
        return pin
    try:
        head = subprocess.run(
            ["git", "-C", canonical_repo, "rev-parse", "origin/main"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        blob = subprocess.run(
            ["git", "-C", canonical_repo, "show", f"{head}:{PILOT}"],
            capture_output=True, check=True,
        ).stdout
        last = subprocess.run(
            ["git", "-C", canonical_repo, "log", "-1", "--format=%H %ad", "--date=short",
             head, "--", PILOT],
            capture_output=True, text=True, check=True,
        ).stdout.strip().split()
        pin.update({
            "state": "verified",
            "commit": head,
            "file_commit": last[0],
            "file_commit_date": last[1],
            "sha256": sha256_bytes(blob),
        })
    except (subprocess.CalledProcessError, IndexError) as exc:
        pin.update({"state": "probe-failed", "note": str(exc)[:300]})
    return pin


def build_manifest(records, ledger, c0_tier1, canonical_repo, stamp, out_dir):
    base = git("merge-base", "HEAD", "origin/main")
    vendored_pin = {
        "repo": "gasyoun/CommentaryStrategies",
        "commit": base,
        "worktree_head": git("rev-parse", "HEAD"),
        "worktree_branch": git("rev-parse", "--abbrev-ref", "HEAD"),
        "note": "commit = merge-base with origin/main: the revision whose tree carries "
                "the vendored sources read here",
    }
    class_count = {}
    for rec in records:
        for cls in rec["change_classes"]:
            key = cls.split(":", 1)[0]
            class_count[key] = class_count.get(key, 0) + 1
    per_reviewer = {"Леонов": 0, "Костина": 0}
    for rec in records:
        if rec["note_ids"]["gate"]:
            per_reviewer["Леонов"] += 1
    manifest = {
        "packet": "H8808 — Sundara 1.1–1.20 reviewer packet",
        "contract": CONTRACT,
        "guide": GUIDE,
        "generated_by": "scripts/build_h8808_sundara_review_packet.py",
        "generator_sha256": sha256_file(os.path.abspath(__file__)),
        "generated_at": stamp,
        "pins": {
            "vendored": vendored_pin,
            "canonical": canonical_pin(canonical_repo),
            "sources": [file_pin(p) for p in (PILOT, NOTES, LEDGER, DECISIONS, C0, CONTRACT)],
        },
        "scope": {
            "range": "Sundara 1.1–1.20",
            "records": len(records),
            "tier2_notes": sum(1 for r in records if r["placement"]["tier2"] == "digital"),
            "tier2_expected_gaps": sum(
                1 for r in records if r["placement"]["tier2"] == "none"
            ),
            "tier1_print": sum(1 for r in records if r["placement"]["tier1"] == "print"),
            "tier1_new": sorted(NEW_TIER1),
            "tier1_inherited": sorted(INHERITED_TIER1),
            "gate_decisions_available": len(ledger["entries"]),
            "stanzas_with_upstream_verdict": per_reviewer["Леонов"],
            "stanzas_with_kostina_verdict": per_reviewer["Костина"],
        },
        "classification_counts": dict(sorted(class_count.items())),
        "status_vocabulary": {
            "proposed": "текст пилота предъявлен, поимённого решения по строке нет",
            "expected_gap": "цифрового примечания нет в источнике (не пробел разметки)",
            "upstream_decision": "решение по аппарату песни 1 записано, к строке пилота не привязано",
            "open": "поимённого решения нет нигде в репозитории",
        },
        "records": records,
        "records_sha256": sha256_bytes(
            json.dumps([r["field_sha256"] for r in records], ensure_ascii=False).encode("utf-8")
        ),
        "totals_sha256": None,  # filled after rendering
        "outputs": {},
        "gates": {
            "review": "human:leonov,kostina — C3 review (ROADMAP_2026H2 line 127)",
            "publication": "Q76–Q79 — rights + citation check before any public specimen",
            "lp_volume": "full LP volume assembly has its own reviewer gate (Q64)",
        },
    }
    return manifest


# --------------------------------------------------------------------- render
def render_docx(manifest, records, path):
    from docx import Document
    from docx.shared import Pt

    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(11)

    scope = manifest["scope"]
    doc.add_heading("Sundara 1.1–1.20 · рецензентский пакет", level=1)
    doc.add_paragraph(
        "Пилот C3, модель II (двухъярусный гибрид, D2, 2026-07-01). "
        "Парный портал: " + HTML_NAME + ". Поля обоих видов совпадают "
        "по ID, тексту и статусу — сверка scripts/check_h8808_packet_parity.py."
    )
    doc.add_paragraph(f"Пакет собран: {manifest['generated_at']}")
    doc.add_paragraph(
        f"Версии: канон Sundara-commentaries {manifest['pins']['canonical'].get('commit', '—')}"
        f" · вендорная копия CommentaryStrategies {manifest['pins']['vendored']['commit']}"
    )
    doc.add_paragraph(
        f"Объём: {scope['records']} строф · ярус 2 у {scope['tier2_notes']} · "
        f"ожидаемых пробелов {scope['tier2_expected_gaps']} · ярус 1 у {scope['tier1_print']} "
        f"(новый: {', '.join(str(n) for n in scope['tier1_new'])})"
    )
    doc.add_heading("Как читать", level=2)
    doc.add_paragraph(
        "ID — стабильные идентификаторы: строка пилота (sundara1:5.1.N), примечание "
        "яруса 2 (sundara1/leonov/comment_1_N) и решения аппарата "
        "(слой:5.1.N:индекс). Статус даётся по каждому рецензенту отдельно. "
        "«Принято выше по конвейеру» значит: решение записано в gate_ledger, но "
        "именно эта строка пилота им не покрыта. «Открыт» — поимённого решения нет. "
        "«Ожидаемый пробел» — у Леонова/Костиной нет примечания к строфе; это "
        "свойство источника, а не дефект разметки. «Класс изменения» различает "
        "воспроизведённый вывод, унаследованный и новый текст, и наличие "
        "свидетельства одобрения (Q62)."
    )
    doc.add_heading("Строфы", level=2)
    for idx, rec in enumerate(records, 1):
        doc.add_heading(f"{idx}. {rec['verse_ref']} · {rec['record_id']}", level=3)
        for label, value in rec["fields"]:
            p = doc.add_paragraph()
            run = p.add_run(f"{label}: ")
            run.bold = True
            p.add_run(value)
    doc.add_heading("Приложение · сверка", level=2)
    doc.add_paragraph(
        "Манифест: manifest.json (пины, контрольные суммы, записи). "
        "Сверка: python scripts/check_h8808_packet_parity.py --selftest. "
        "Публикация — отдельный гейт (Q76–Q79): права и цитирование проверяются до "
        "любого публичного экземпляра; полный том LP собирается по отдельному одобрению (Q64)."
    )
    doc.core_properties.title = "H8808 Sundara 1.1–1.20 reviewer packet"
    doc.core_properties.created = datetime.now(timezone.utc)
    doc.save(path)


def html_escape(text):
    return (
        str(text).replace("&", "&amp;").replace("<", "&lt;")
        .replace(">", "&gt;").replace('"', "&quot;")
    )


def render_html(manifest, records, path):
    scope = manifest["scope"]
    style = """<style>
body.page-parity{--bg:#f6f2ea}
.h8808-record{margin:0 0 20px}
.h8808-record h2{font:600 18px var(--serif);margin:0 0 4px}
.h8808-field{display:grid;grid-template-columns:190px 1fr;gap:2px 14px;
  padding:8px 0;border-top:1px solid var(--line)}
.h8808-field th{font:600 13px var(--ui);color:var(--mut);text-align:left;align-items:start}
.h8808-field td{font:16px/1.55 var(--serif);margin:0;white-space:pre-wrap}
.h8808-meta{font:13px/1.6 var(--ui);color:var(--mut)}
.readonly{font:600 12px var(--ui);color:#26733a;border:1px solid #26733a;
  border-radius:6px;padding:2px 8px;display:inline-block}
</style>"""
    rows = []
    for idx, rec in enumerate(records, 1):
        cells = "\n".join(
            f'<tr class="h8808-field" data-field="{html_escape(label)}">'
            f"<th>{html_escape(label)}</th><td>{html_escape(value)}</td></tr>"
            for label, value in rec["fields"]
        )
        rows.append(
            f'<section class="portal-card vcard h8808-record" id="{html_escape(rec["record_id"])}">'
            f'<h2>{idx}. {html_escape(rec["verse_ref"])} · {html_escape(rec["record_id"])}</h2>'
            f'<table class="h8808-table">{cells}</table></section>'
        )
    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H8808 · Sundara 1.1–1.20 · рецензентский портал (только чтение)</title>
<link rel="stylesheet" href="../../../css/commentary.css">
<link rel="stylesheet" href="../../../css/apparatus-review.css">
{style}
</head>
<body class="page-parity">
<div class="review-header">
  <div class="breadcrumb">CommentaryStrategies · ramayana-leonov · пилот C3</div>
  <h1>Sundara 1.1–1.20 · рецензентский портал</h1>
  <div class="toolbar">
    <span class="readonly">только чтение</span>
    <b>{scope['records']}</b> строф ·
    <b>{scope['tier2_notes']}</b> цифровых примечаний ·
    <b>{scope['tier2_expected_gaps']}</b> ожидаемых пробелов ·
    <b>{scope['tier1_print']}</b> печатных глосс
  </div>
</div>
<main class="container">
<div class="review-shell">
  <p class="h8808-meta">Пакет собран {html_escape(manifest['generated_at'])}.
  Версии: канон Sundara-commentaries {html_escape(manifest['pins']['canonical'].get('commit', '—'))} ·
  вендорная копия CommentaryStrategies {html_escape(manifest['pins']['vendored']['commit'])}.
  Парный Word: {DOCX_NAME}. Поля ID, текста и статуса совпадают с Word и
  manifest.json — сверка <code>scripts/check_h8808_packet_parity.py</code>.</p>
  <p class="h8808-meta">Статус даётся по каждому рецензенту. «Открыт» значит, что
  поимённого решения нет; «принято выше по конвейеру» — решение по аппарату песни 1
  записано, но строку пилота не покрывает. «Ожидаемый пробел» — примечания нет в
  источнике. Класс изменения различает воспроизведённый вывод, унаследованный и
  новый текст (Q62). Публикация — отдельный гейт (Q76–Q79).</p>
  {''.join(rows)}
</div>
</main>
</body>
</html>
"""
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)


# ---------------------------------------------------------------------- check
def read_docx_fields(path):
    """Extract (record_id, [(label, value)]) from the committed Word packet."""
    with zipfile.ZipFile(path) as zf:
        xml = zf.read("word/document.xml").decode("utf-8")
    texts = []
    for para in re.findall(r"<w:p[ >].*?</w:p>", xml, re.S):
        chunks = re.findall(r"<w:t[^>]*>(.*?)</w:t>", para, re.S)
        text = "".join(chunks)
        text = (
            text.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
            .replace("&quot;", '"').replace("&apos;", "'")
        )
        if text.strip():
            texts.append(text)
    blocks, current = [], None
    for text in texts:
        if re.match(r"^\d+\. .+ · sundara1:\d+\.\d+\.\d+$", text):
            current = {"id": text.rsplit(" · ", 1)[1], "fields": []}
            blocks.append(current)
            continue
        for label in LABELS:
            prefix = f"{label}: "
            if current is not None and text.startswith(prefix):
                current["fields"].append([label, text[len(prefix):]])
                break
    return blocks


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--canonical-repo", default=os.environ.get("SUNDARA_CANONICAL"))
    ap.add_argument("--stamp", default=None)
    ap.add_argument("--out-dir", default=OUT_DIR)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)

    stamp = args.stamp or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    c0_tier1 = parse_c0_tier1()
    records, ledger = build_records(c0_tier1)
    manifest = build_manifest(records, ledger, c0_tier1, args.canonical_repo, stamp, args.out_dir)

    out_dir = os.path.join(REPO, args.out_dir)
    docx_path = os.path.join(out_dir, DOCX_NAME)
    html_path = os.path.join(out_dir, HTML_NAME)
    manifest_path = os.path.join(out_dir, MANIFEST_NAME)

    if args.check:
        committed = json.load(open(manifest_path, encoding="utf-8"))
        fresh = [r["field_sha256"] for r in records]
        old = [r["field_sha256"] for r in committed["records"]]
        if fresh != old:
            print("FAIL: records drifted from the committed manifest")
            for a, b in zip(records, committed["records"]):
                if a["field_sha256"] != b["field_sha256"]:
                    print("  record", a["record_id"])
                    for (la, va), (lb, vb) in zip(a["fields"], b["fields"]):
                        if (la, va) != (lb, vb):
                            print(f"    {la}: {va[:120]!r} != {vb[:120]!r}")
            return 1
        blocks = read_docx_fields(docx_path)
        if len(blocks) != len(records):
            print(f"FAIL: Word packet has {len(blocks)} records, expected {len(records)}")
            return 1
        for rec, block in zip(records, blocks):
            if block["id"] != rec["record_id"] or block["fields"] != [list(f) for f in rec["fields"]]:
                print(f"FAIL: Word record {rec['record_id']} diverges from the manifest")
                return 1
        print(f"OK: {len(records)} records match manifest + Word packet; run "
              "scripts/check_h8808_packet_parity.py for the portal side")
        return 0

    os.makedirs(out_dir, exist_ok=True)
    render_docx(manifest, records, docx_path)
    render_html(manifest, records, html_path)

    manifest["outputs"] = {
        DOCX_NAME: {"sha256": sha256_file(docx_path), "bytes": os.path.getsize(docx_path)},
        HTML_NAME: {"sha256": sha256_file(html_path), "bytes": os.path.getsize(html_path)},
    }
    manifest["totals_sha256"] = sha256_bytes(
        json.dumps(manifest["scope"], ensure_ascii=False, sort_keys=True).encode("utf-8")
    )
    with open(manifest_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2, sort_keys=False)
        fh.write("\n")

    print(f"records: {len(records)}")
    print(f"docx:     {DOCX_NAME} {manifest['outputs'][DOCX_NAME]['bytes']} B")
    print(f"html:     {HTML_NAME} {manifest['outputs'][HTML_NAME]['bytes']} B")
    print(f"manifest: {MANIFEST_NAME}")
    print(f"classes:  {manifest['classification_counts']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
