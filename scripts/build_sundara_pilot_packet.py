#!/usr/bin/env python3
"""Build the reviewer packet (Word + read-only portal view) for the C3 Sundara 1.1-1.20 pilot.

Deliverable of H8808 / Q61-Q81 of docs/PORTFOLIO_REVIEW_SUNDARA_2026-12-02.md.

Inputs (all pinned by sha256 + git rev in the manifest):
  data/sundara1_pilot_c3_20.json          -- canonical pilot artifact (vendored copy of Sundara-commentaries)
  data/leonov_own_notes.json              -- tier-2 source of truth for every digital note
  ramayana-leonov/C0_SPECIMENS_SUNDARA1.md-- C0.2 source of the inherited print glosses
  data/apparatus/gate_ledger.json         -- per-reviewer apparatus verdicts (reviewer evidence)

Outputs (data/packet/):
  sundara1_pilot_c3_20_packet.docx        -- compact Word packet, one record table per stanza
  sundara1_pilot_c3_20_packet.md          -- the same records as Markdown (diffable build source)
  sundara1_pilot_c3_20_portal.html        -- read-only portal view, same IDs / texts / statuses
  sundara1_pilot_c3_20_manifest.json      -- source pins, checksums, per-view record digests, parity claim

Modes:
  (default)          build the three views + manifest
  --check            re-read the committed views, re-derive the records from the pinned sources and
                     compare ID/text/status field by field; exit 1 on any drift. Also asserts that the
                     committed manifest still pins the current input bytes (staleness gate).
  --selftest         positive and negative controls of the comparison itself; exit 1 if the negative
                     control fails to notice a mutated text/status.
  --verify-upstream CLONE
                     compare the pinned pilot artifact byte-for-byte with its canonical home
                     (gasyoun/Sundara-commentaries) and print the receipt line.

Design note: the packet deliberately records no wall-clock timestamp and no self-referential
repository revision, so it does not inherit the two-commit staleness of the 68-sarga portal
(docs/REVIEW_PORTAL_PROVENANCE_CONTRACT.md). The pins are input-file sha256 plus the last commit
that touched each input, both of which only move when the input actually moves.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import subprocess
import sys
from html.parser import HTMLParser

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
OUT_DIR = os.path.join(REPO, "data", "packet")

PACKET = "sundara1-pilot-c3-20"
SCOPE = "Sundara 5.1.1-5.1.20 (C3, model II)"
N_VERSES = 20

CANON = "data/sundara1_pilot_c3_20.json"
TIER2_SRC = "data/leonov_own_notes.json"
TIER1_C02_SRC = "ramayana-leonov/C0_SPECIMENS_SUNDARA1.md"
GATE_LEDGER = "data/apparatus/gate_ledger.json"
CONTRACT = "docs/REVIEW_PORTAL_PROVENANCE_CONTRACT.md"
UPSTREAM = "gasyoun/Sundara-commentaries"

WORD = "sundara1_pilot_c3_20_packet.docx"
WORD_MD = "sundara1_pilot_c3_20_packet.md"
PORTAL = "sundara1_pilot_c3_20_portal.html"
MANIFEST = "sundara1_pilot_c3_20_manifest.json"

NO_TIER2 = "\u2014 \u043d\u0435\u0442 \u043f\u0440\u0438\u043c\u0435\u0447\u0430\u043d\u0438\u044f \u0432 \u0438\u0441\u0442\u043e\u0447\u043d\u0438\u043a\u0435 (\u043e\u0436\u0438\u0434\u0430\u0435\u043c\u044b\u0439 \u043f\u0440\u043e\u0431\u0435\u043b; C3 \u00ab\u0427\u0442\u043e \u043d\u0435 \u0441\u0434\u0435\u043b\u0430\u043d\u043e\u00bb)"
NO_TIER1 = "\u2014 \u043f\u0435\u0447\u0430\u0442\u043d\u043e\u0433\u043e \u0433\u043b\u043e\u0441\u0441\u0430 \u043d\u0435\u0442 (\u043e\u0441\u043e\u0437\u043d\u0430\u043d\u043d\u043e, \u043a\u0430\u043a \u0432 C0.2)"
NO_VARIANT = "\u2014 \u043d\u0435\u0442"

# field key -> (label, is_long)
FIELDS = [
    ("id", "ID заметки", False),
    ("verse", "Строфа", False),
    ("urn", "URN", False),
    ("sanskrit", "Стих (IAST)", True),
    ("translation", "Перевод (М. Леонов)", True),
    ("tier1", "Ярус 1 — печатный глосс", True),
    ("tier2", "Ярус 2 — цифровое примечание", True),
    ("placement", "Размещение (Q69)", False),
    ("category", "Классификация изменения (Q62)", False),
    ("variant", "Предлагаемый вариант (Q63)", True),
    ("sources", "Источники", False),
    ("status_leonov", "Статус · Леонов", True),
    ("status_kostina", "Статус · Костина", True),
]
LABEL = {k: lab for k, lab, _ in FIELDS}
KEY_BY_LABEL = {lab: k for k, lab, _ in FIELDS}
LONG = {k for k, _, is_long in FIELDS}


def norm(s: str) -> str:
    return " ".join(str(s).split())


def sha256_path(rel: str) -> str:
    with open(os.path.join(REPO, rel), "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def git_rev(rel: str) -> str:
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%H", "--", rel],
            cwd=REPO, capture_output=True, text=True, check=True,
        )
        return out.stdout.strip() or ""
    except Exception:
        return ""


def load_json(rel: str):
    with open(os.path.join(REPO, rel), encoding="utf-8") as fh:
        return json.load(fh)


# --------------------------------------------------------------------------- records


def gate_ledger_census():
    """Per-reviewer verdict census for pilot verses 5.1.1-5.1.20 from the apparatus gate ledger."""
    led = load_json(GATE_LEDGER)
    entries = led.get("entries", {})
    per_reviewer = {}
    per_verse = {}
    for key, entry in entries.items():
        vid = str(entry.get("verse_id", ""))
        parts = vid.split(".")
        if len(parts) != 3 or parts[0] != "5" or parts[1] != "1":
            continue
        if not parts[2].isdigit() or not (1 <= int(parts[2]) <= N_VERSES):
            continue
        for reviewer, verdict in (entry.get("verdicts") or {}).items():
            per_reviewer.setdefault(reviewer, 0)
            per_reviewer[reviewer] += 1
            per_verse.setdefault(vid, {}).setdefault(reviewer, []).append(
                {"decision_id": key, "action": verdict.get("action"),
                 "gated_date": verdict.get("gated_date")}
            )
    meta = led.get("_meta", {})
    return per_reviewer, per_verse, meta.get("last_applied") or {}


def build_records():
    canon = load_json(CANON)
    verses = canon["verses"]
    leonov = load_json(TIER2_SRC)
    tier2_by_verse = {
        int(n["verse"]): n for n in leonov["notes"]
        if n.get("sarga") == 1 and int(n.get("verse", 0)) <= N_VERSES
    }
    spec_raw = open(os.path.join(REPO, TIER1_C02_SRC), encoding="utf-8").read()
    spec = norm(spec_raw)
    per_reviewer, per_verse, last_applied = gate_ledger_census()

    records = []
    for v in verses:
        vid = int(v["shloka_addr"].rsplit(".", 1)[-1])
        key = f"5.1.{vid}"
        tier2_raw = v.get("tier2_digital_note")
        tier1_raw = v.get("tier1_print_gloss")
        tier2 = norm(tier2_raw) if tier2_raw else NO_TIER2
        tier1 = norm(tier1_raw) if tier1_raw else NO_TIER1

        # Q62 classification, derived (not hardcoded): an inherited print gloss is one that is
        # quoted verbatim by the C0.2 specimen document.
        if not tier1_raw:
            category = "ярус 1 отсутствует; ярус 2 из источника" if tier2_raw else "примечания нет (ожидаемый пробел)"
            variant = NO_VARIANT
        elif norm(tier1_raw)[:40] in spec:
            category = "унаследовано из C0.2 (ярус 1 прошёл калибровку аппарата II)"
            variant = NO_VARIANT
        else:
            category = "новый краткий глосс — редакционное изменение (Q62)"
            variant = tier1
        if v.get("axis_2_kazansky"):
            category += f"; ось 2 (Казанский) = {v['axis_2_kazansky']}, первый проход, не ратифицирован"

        # Q69 placement
        if tier1_raw and tier2_raw:
            placement = "печать + цифровой (оба яруса)"
        elif tier1_raw:
            placement = "печать"
        elif tier2_raw:
            placement = "цифровой"
        else:
            placement = "— (примечания нет: ожидаемый пробел, размещение не требуется)"

        # reviewer positions: evidence where it exists, otherwise explicitly open
        ev = per_verse.get(key, {})
        leo_n = len(ev.get("Леонов", []))
        kos_n = len(ev.get("Костина", []))
        leo_st = "открыт по пилотной заметке — голос по этому тексту не зафиксирован"
        if leo_n:
            dates = sorted({x["gated_date"] for x in (ev["Леонов"]) if x.get("gated_date")})
            leo_st += (f" · свидетельство: аппаратные примечания песни 1 приняты ({leo_n} вердикт(ов), "
                       f"{', '.join(dates) or 'дата не указана'}; gate_ledger)")
        else:
            leo_st += " · прямых свидетельств по строфе нет"
        kos_st = "открыт — голос по пилотной заметке не зафиксирован"
        if kos_n:
            kos_st += f" · свидетельство: {kos_n} вердикт(ов) в gate_ledger"
        else:
            kos_st += " · прямых свидетельств нет (0 вердиктов в gate_ledger)"

        # source references, per record
        src = []
        if tier2_raw:
            n2 = tier2_by_verse.get(vid)
            idx = f"verse {vid}" if n2 else "verse ?"
            src_ed = (n2.get("editor") or "не указан") if n2 else "?"
            src.append(f"{TIER2_SRC} ({idx}, editor={src_ed}) · канон editor={v.get('editor') or '—'}")
        if tier1_raw:
            src.append(TIER1_C02_SRC if "унаследовано" in category else
                       f"{CANON} (TIER1_NEW, scripts/build_c3_sundara1_pilot.py)")
        parallel = [name for name, k in (("Бхушана", "govindaraja_bhusana_raw"), ("Тилака", "tilaka_raw"),
                                        ("Широмани", "siromani_raw"), ("Таттвадипика", "tattvadipika_raw"))
                    if v.get(k)]
        if parallel:
            src.append("параллельный слой: " + ", ".join(parallel) + " (сырой санскрит, перевода нет)")
        src.append(f"канон: {CANON}")

        rec = {
            "id": v["comment_id"],
            "verse": v["shloka_addr"],
            "urn": v.get("urn") or "—",
            "sanskrit": norm(v.get("sanskrit_iast") or "—"),
            "translation": norm(v.get("translation_ru") or "—"),
            "tier1": tier1,
            "tier2": tier2,
            "placement": placement,
            "category": category,
            "variant": variant,
            "sources": "; ".join(src),
            "status_leonov": leo_st,
            "status_kostina": kos_st,
        }
        records.append(rec)

    stats = {
        "stanzas": len(records),
        "with_tier2": sum(1 for r in records if r["tier2"] != NO_TIER2),
        "without_tier2": sum(1 for r in records if r["tier2"] == NO_TIER2),
        "with_tier1": sum(1 for r in records if r["tier1"] != NO_TIER1),
        "tier1_inherited_c02": sum(1 for r in records if "унаследовано из C0.2" in r["category"]),
        "tier1_proposed_new": sum(1 for r in records if r["variant"] != NO_VARIANT),
        "duplicate_ids": len(records) - len({r["id"] for r in records}),
        "closed_status_fields": sum(
            1 for r in records for f in ("status_leonov", "status_kostina")
            if "согласован" in r[f] or "принято" in r[f]),
    }
    reviewers = {
        "Леонов": {"gated_apparatus_verdicts_in_pilot_range": per_reviewer.get("Леонов", 0),
                   "pilot_note_verdicts": 0,
                   "last_applied": last_applied,
                   "position": "evidence at apparatus-note level only; pilot tier-2 note not voted -> open"},
        "Костина": {"gated_apparatus_verdicts_in_pilot_range": per_reviewer.get("Костина", 0),
                    "pilot_note_verdicts": 0,
                    "position": "no recorded verdict for the pilot -> open (gate human:leonov,kostina)"},
    }
    # independent re-derivation of the two content layers from their own pinned sources,
    # without trusting the pilot artifact: tier 2 must equal the Leonov/Kostina note verbatim,
    # and each tier-1 gloss must be classifiable as quoted-by-C0.2 or new.
    tier2_mismatch = []
    for r in records:
        vid = int(r["verse"].rsplit(".", 1)[-1])
        src_note = tier2_by_verse.get(vid)
        if r["tier2"] == NO_TIER2:
            if src_note is not None:
                tier2_mismatch.append(f"5.1.{vid}: pilot has no tier 2 but source has a note")
            continue
        if src_note is None:
            tier2_mismatch.append(f"5.1.{vid}: pilot has tier 2 but source has no note")
        elif norm(src_note.get("raw_text", "")) != r["tier2"]:
            tier2_mismatch.append(f"5.1.{vid}: tier 2 differs from {TIER2_SRC}")
    checks = {
        "tier2_rederivation": {
            "against": TIER2_SRC,
            "checked": stats["with_tier2"] + stats["without_tier2"],
            "exact": (stats["with_tier2"] + stats["without_tier2"]) - len(tier2_mismatch),
            "mismatches": tier2_mismatch,
        },
        "tier1_rederivation": {
            "against": TIER1_C02_SRC,
            "inherited": stats["tier1_inherited_c02"],
            "inherited_found_verbatim": sum(
                1 for r in records
                if "унаследовано из C0.2" in r["category"] and r["tier1"] != NO_TIER1),
            "proposed_new": stats["tier1_proposed_new"],
            "proposed_new_absent_from_c02": sum(
                1 for r in records
                if r["variant"] != NO_VARIANT and r["variant"][:40] not in spec),
        },
    }
    return records, stats, reviewers, checks


SUMMARY_HEAD = ["ID заметки", "Строфа", "Ярус 1", "Ярус 2", "Размещение", "Леонов", "Костина"]


def summary_rows(records):
    """The at-a-glance table, derived from the records (never a second source of truth)."""
    return [
        [r["id"], r["verse"],
         "есть" if r["tier1"] != NO_TIER1 else "—",
         "есть" if r["tier2"] != NO_TIER2 else "—",
         r["placement"],
         "открыт" if "открыт" in r["status_leonov"] else "?",
         "открыт" if "открыт" in r["status_kostina"] else "?"]
        for r in records
    ]


def records_digest(records) -> str:
    blob = json.dumps([[r[k] for k, _, _ in FIELDS] for r in records], ensure_ascii=False)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def normalize_docx(path) -> None:
    """Rewrite the docx zip with a constant entry timestamp so its bytes are reproducible.

    python-docx stamps every zip entry with the current wall clock, so two builds of
    identical content differ byte-for-byte and no artifact checksum can be pinned:
    a routine rebuild dirties the tree and a reviewer comparing sha256 sees drift that
    carries no editorial meaning. Re-writing each entry with the fixed DOS epoch
    (1980-01-01), the same order and the same compression makes the file
    content-addressed, so the manifest can pin it (H8808).

    The "version made by" host byte is pinned too (H9008). ZipInfo defaults it to
    0 on Windows and 3 on every other OS, so a rebuild on macOS/Linux differed
    from a Windows-built artifact in exactly one byte per entry (17 bytes here,
    all members byte-identical) and the pinned checksum was not re-derivable
    there. 0 is what the committed packet already carries, so pinning it keeps
    the committed docx hash valid on every platform.
    """
    import io
    import zipfile

    with open(path, "rb") as fh:
        raw = fh.read()
    buf = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(raw)) as src, zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as dst:
        for info in src.infolist():
            zi = zipfile.ZipInfo(info.filename, date_time=(1980, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.create_system = 0
            zi.external_attr = 0o600 << 16
            dst.writestr(zi, src.read(info.filename))
    with open(path, "wb") as fh:
        fh.write(buf.getvalue())


def artifact_hashes() -> dict:
    """sha256 of the three committed views — the checksums a reviewer can re-derive."""
    return {name: sha256_path(os.path.join("data", "packet", name))
            for name in (WORD, WORD_MD, PORTAL)}


# --------------------------------------------------------------------------- Word


def build_docx(records, stats, pins, path):
    from docx import Document
    from docx.shared import Cm, Pt
    import datetime

    doc = Document()
    doc.core_properties.title = "Сундараканда 5.1.1-5.1.20 — пакет рецензента (C3, модель II)"
    doc.core_properties.author = "Dr. Mārcis Gasūns"
    doc.core_properties.created = datetime.datetime(2026, 12, 6, 12, 0, 0)
    doc.core_properties.modified = datetime.datetime(2026, 12, 6, 12, 0, 0)

    doc.add_heading("Сундараканда 5.1.1-5.1.20 — пакет рецензента", level=0)
    doc.add_paragraph(f"Пилот C3, модель II (двухъярусный гибрид). Область: {SCOPE}. "
                      f"Строф: {stats['stanzas']}; с цифровым примечанием: {stats['with_tier2']}; "
                      f"ожидаемых пробелов: {stats['without_tier2']}.")
    doc.add_paragraph(
        "Гейт: человеческий — {human:leonov,kostina}. Ни одна заметка в этом пакете не считается "
        "согласованной: статус каждой позиции рецензента указан в записи. Пакет — редакционное "
        "предложение и свидетельства, нужные для решения, а не решение."
    )
    doc.add_paragraph(
        "Как читать: одна таблица на строфу. ID заметки устойчив и совпадает с портальным видом; "
        "«Размещение» — предложение печать/цифровой; «Предлагаемый вариант» — редакционное "
        "изменение, одобрение которого не привязано к точному тексту (Q63); «Источники» — "
        "пиннутые файлы и ключи, из которых собрана запись."
    )
    doc.add_paragraph(f"Пины: {CANON} sha256 {pins[CANON]['sha256'][:16]}… · "
                      f"{TIER2_SRC} sha256 {pins[TIER2_SRC]['sha256'][:16]}… · "
                      f"parity: см. data/packet/{MANIFEST}")

    doc.add_heading("Сводка", level=1)
    table = doc.add_table(rows=1, cols=len(SUMMARY_HEAD))
    table.style = "Table Grid"
    for i, h in enumerate(SUMMARY_HEAD):
        table.rows[0].cells[i].text = h
    for row in summary_rows(records):
        cells = table.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = val

    doc.add_heading("Записи", level=1)
    for r in records:
        doc.add_heading(f"{r['verse']} · {r['id']}", level=2)
        t = doc.add_table(rows=0, cols=2)
        t.style = "Table Grid"
        for key, lab, _ in FIELDS:
            cells = t.add_row().cells
            cells[0].text = lab
            cells[1].text = r[key]
            cells[0].width = Cm(4.2)
            cells[1].width = Cm(12.5)
            for p in cells[0].paragraphs:
                for run in p.runs:
                    run.bold = True
                    run.font.size = Pt(9)
            for p in cells[1].paragraphs:
                for run in p.runs:
                    run.font.size = Pt(9)
    doc.add_paragraph("_Dr. Mārcis Gasūns_")
    doc.save(path)


def build_md(records, stats, pins, path):
    lines = [
        "# Сундараканда 5.1.1-5.1.20 — пакет рецензента (C3, модель II)",
        "",
        "_Сгенерировано `scripts/build_sundara_pilot_packet.py`; не редактировать вручную._",
        "",
        f"Область: {SCOPE}. Строф: {stats['stanzas']}; с цифровым примечанием: {stats['with_tier2']}; "
        f"ожидаемых пробелов: {stats['without_tier2']}.",
        "",
        "Гейт: **{human:leonov,kostina}** — ни одна заметка не считается согласованной.",
        "",
    ]
    for r in records:
        lines.append(f"## {r['verse']} · {r['id']}")
        lines.append("")
        for key, lab, _ in FIELDS:
            lines.append(f"- **{lab}:** {r[key]}")
        lines.append("")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")


# --------------------------------------------------------------------------- portal


def build_portal(records, stats, pins, path):
    esc = lambda s: html.escape(str(s), quote=False)
    rows = []
    for r in records:
        body = []
        for key, lab, _ in FIELDS:
            cls = "v long" if key in LONG else "v"
            body.append(f'      <tr><th scope="row">{esc(lab)}</th>'
                        f'<td class="{cls}" data-field="{key}">{esc(r[key])}</td></tr>')
        rows.append(
            f'  <table class="note-record" id="{esc(r["id"]).replace("/", "-")}">\n'
            f'    <caption>{esc(r["verse"])} · {esc(r["id"])}</caption>\n'
            + "\n".join(body) + "\n  </table>")
    summary = []
    for row in summary_rows(records):
        summary.append('<tr class="summary-row" data-record="{}">'.format(esc(row[0]))
                       + "".join(f'<td data-summary="{i}">{esc(v)}</td>' for i, v in enumerate(row))
                       + "</tr>")
    page = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Сундараканда 5.1.1-5.1.20 — пакет рецензента (портал, только чтение)</title>
<link rel="stylesheet" href="../../css/commentary.css">
<style>
 body{{font-family:"Charis SIL","Gentium Plus",Georgia,serif;max-width:60rem;margin:2rem auto;padding:0 1rem;line-height:1.45;color:#1b1b1b}}
 h1{{font-size:1.4rem}} h2{{font-size:1.1rem;margin-top:2rem}}
 table{{border-collapse:collapse;width:100%;margin:.6rem 0 1.6rem}}
 th,td{{border:1px solid #c9c9c9;padding:.35rem .5rem;vertical-align:top;text-align:left;font-size:.94rem}}
 th{{background:#f4f2ee;width:16rem}} caption{{text-align:left;font-weight:700;padding:.3rem 0}}
 td.long{{white-space:normal}} .meta{{font-size:.86rem;color:#555}}
 .pins code{{font-size:.82rem}} table.summary th{{width:auto}}
</style>
</head>
<body>
<main class="container">
<h1>Сундараканда 5.1.1-5.1.20 — пакет рецензента</h1>
<p class="meta">Пилот C3, модель II. Область: {esc(SCOPE)}. Строф: {stats['stanzas']} · с цифровым
примечанием: {stats['with_tier2']} · ожидаемых пробелов: {stats['without_tier2']}.
Гейт: <strong>{{human:leonov,kostina}}</strong> — ни одна заметка не считается согласованной.
Вид только для чтения; решения принимаются в согласованном канале рецензента.</p>
<p class="meta pins">Пины: <code>{esc(CANON)}</code> sha256 {esc(pins[CANON]['sha256'])} ·
<code>{esc(TIER2_SRC)}</code> sha256 {esc(pins[TIER2_SRC]['sha256'])}</p>
<h2>Сводка</h2>
<table class="summary" id="summary-table">
<tr><th>ID заметки</th><th>Строфа</th><th>Ярус 1</th><th>Ярус 2</th><th>Размещение</th><th>Леонов</th><th>Костина</th></tr>
{chr(10).join(summary)}
</table>
<h2>Записи</h2>
{chr(10).join(rows)}
<p class="meta">_Dr. Mārcis Gasūns_</p>
</main>
</body>
</html>
"""
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)


# --------------------------------------------------------------------------- extraction


class PortalParser(HTMLParser):
    """Collect what the reviewer actually sees: note-record fields and the summary rows."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.records = []
        self.summary = []
        self._rec = None
        self._field = None
        self._sum_row = None
        self._sum_idx = None
        self._buf = []

    def _flush(self):
        text = norm("".join(self._buf))
        if self._sum_row is not None and self._sum_idx is not None:
            self._sum_row[str(self._sum_idx)] = text
        elif self._rec is not None and self._field is not None:
            self._rec[self._field] = text
        self._buf = []
        self._field = None
        self._sum_idx = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class") or ""
        if tag == "table" and "note-record" in cls:
            self._rec = {}
        elif tag == "table" and a.get("id") == "summary-table":
            self._rec = None
        elif tag == "tr" and a.get("data-record"):
            self._sum_row = {"id": norm(a["data-record"])}
            self.summary.append(self._sum_row)
        elif tag == "td" and self._sum_row is not None and a.get("data-summary") is not None:
            self._sum_idx = int(a["data-summary"])
            self._buf = []
        elif tag == "td" and self._rec is not None and a.get("data-field"):
            self._field = a["data-field"]
            self._buf = []
        elif tag == "br":
            self._buf.append(" ")

    def handle_endtag(self, tag):
        if tag == "td":
            self._flush()
        elif tag == "tr":
            self._sum_row = None
        elif tag == "table":
            if self._rec is not None:
                self.records.append(self._rec)
                self._rec = None

    def handle_data(self, data):
        if self._field is not None or self._sum_idx is not None:
            self._buf.append(data)


def extract_portal(path):
    p = PortalParser()
    with open(path, encoding="utf-8") as fh:
        p.feed(fh.read())
    return p.records, p.summary


def extract_md(path):
    """Read the diffable build source back: `- **Label:** value` under `## <verse> · <id>`."""
    out = []
    cur = None
    for line in open(path, encoding="utf-8"):
        if line.startswith("## "):
            cur = {}
            out.append(cur)
            continue
        if cur is None or not line.startswith("- **"):
            continue
        body = line[4:]
        if ":**" not in body:
            continue
        lab, val = body.split(":**", 1)
        key = KEY_BY_LABEL.get(lab.strip())
        if key:
            cur[key] = norm(val.strip())
    return [r for r in out if "id" in r]


def extract_docx_summary(path):
    from docx import Document
    doc = Document(path)
    for table in doc.tables:
        rows = [[c.text for c in row.cells] for row in table.rows]
        if rows and len(rows[0]) == len(SUMMARY_HEAD) and rows[0][0] == SUMMARY_HEAD[0]:
            return [[norm(v) for v in row] for row in rows[1:]]
    return []


def extract_docx(path):
    from docx import Document
    doc = Document(path)
    out = []
    for table in doc.tables:
        rows = [[c.text for c in row.cells] for row in table.rows]
        if len(rows) != len(FIELDS) or len(rows[0]) != 2:
            continue
        if rows[0][0] != LABEL["id"]:
            continue
        rec = {}
        ok = True
        for lab, val in rows:
            key = KEY_BY_LABEL.get(lab)
            if key is None:
                ok = False
                break
            rec[key] = norm(val)
        if ok:
            out.append(rec)
    return out


# --------------------------------------------------------------------------- compare


def compare(expected, actual, view):
    """Field-by-field comparison; returns list of human-readable mismatch lines."""
    problems = []
    by_id = {r.get("id"): r for r in actual}
    if len(actual) != len(expected):
        problems.append(f"{view}: record count {len(actual)} != expected {len(expected)}")
    seen = set()
    for exp in expected:
        rid = exp["id"]
        got = by_id.get(rid)
        if got is None:
            problems.append(f"{view}: missing record {rid}")
            continue
        seen.add(rid)
        for key, lab, _ in FIELDS:
            if norm(exp[key]) != norm(got.get(key, "")):
                problems.append(f"{view}: {rid} field {key} differs")
    for rid in set(by_id) - seen:
        problems.append(f"{view}: unexpected record {rid}")
    return problems


def compare_summary(expected, actual, view):
    problems = []
    if len(actual) != len(expected):
        problems.append(f"{view} summary: {len(actual)} rows != expected {len(expected)}")
    for i, exp in enumerate(expected):
        if i >= len(actual):
            break
        got = actual[i]
        got = [got[j] for j in range(len(exp))] if isinstance(got, list) else got
        for j, val in enumerate(exp):
            if norm(val) != norm(got[j] if isinstance(got, list) else got.get(str(j), "")):
                problems.append(f"{view} summary: row {i + 1} column {j} differs")
    return problems


def staleness_pins():
    pins = {}
    for rel in (CANON, TIER2_SRC, TIER1_C02_SRC, GATE_LEDGER, CONTRACT):
        pins[rel] = {"sha256": sha256_path(rel), "git_rev": git_rev(rel)}
    return pins


# --------------------------------------------------------------------------- commands


def cmd_build():
    records, stats, reviewers, content_checks = build_records()
    pins = staleness_pins()
    os.makedirs(OUT_DIR, exist_ok=True)
    docx_path = os.path.join(OUT_DIR, WORD)
    build_docx(records, stats, pins, docx_path)
    normalize_docx(docx_path)
    build_md(records, stats, pins, os.path.join(OUT_DIR, WORD_MD))
    build_portal(records, stats, pins, os.path.join(OUT_DIR, PORTAL))

    word_recs = extract_docx(docx_path)
    portal_recs, portal_summary = extract_portal(os.path.join(OUT_DIR, PORTAL))
    exp_summary = summary_rows(records)
    parity = (compare(records, word_recs, "word")
              + compare(records, portal_recs, "portal")
              + compare_summary(exp_summary, extract_docx_summary(docx_path), "word")
              + compare_summary(exp_summary, portal_summary, "portal"))

    manifest = {
        "packet": PACKET,
        "owner": "CommentaryStrategies",
        "scope": SCOPE,
        "gate": "{human:leonov,kostina}",
        "contracts": ["Q61-Q81 (Uprava docs/PORTFOLIO_REVIEW_SUNDARA_2026-12-02.md)", CONTRACT],
        "pins": pins,
        "counts": stats,
        "reviewers": reviewers,
        "views": {
            "word": f"data/packet/{WORD}",
            "word_source": f"data/packet/{WORD_MD}",
            "portal": f"data/packet/{PORTAL}",
        },
        "artifacts": artifact_hashes(),
        "records_digest": records_digest(records),
        "view_records_digest": {
            "word": records_digest(word_recs) if len(word_recs) == len(records) else None,
            "portal": records_digest(portal_recs) if len(portal_recs) == len(records) else None,
            "markdown": (records_digest(extract_md(os.path.join(OUT_DIR, WORD_MD)))
                         if len(extract_md(os.path.join(OUT_DIR, WORD_MD))) == len(records) else None),
        },
        "summary_rows_digest": hashlib.sha256(
            json.dumps(summary_rows(records), ensure_ascii=False).encode("utf-8")).hexdigest(),
        "checks": {
            "parity_word_portal_canonical": "PASS" if not parity else "FAIL",
            "parity_problems": parity,
            **content_checks,
        },
    }
    with open(os.path.join(OUT_DIR, MANIFEST), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")

    print(f"records={len(records)} word={len(word_recs)} portal={len(portal_recs)} "
          f"digest={manifest['records_digest'][:16]} parity={'PASS' if not parity else 'FAIL'} "
          f"tier2={content_checks['tier2_rederivation']['exact']}/{content_checks['tier2_rederivation']['checked']}")
    if parity:
        for p in parity:
            print("  " + p)
        return 1
    return 0


def cmd_check():
    records, stats, _, content_checks = build_records()
    problems = []
    committed = os.path.join(OUT_DIR, MANIFEST)
    if not os.path.exists(committed):
        print(f"FAIL: {MANIFEST} missing")
        return 1
    man = load_json(os.path.join("data", "packet", MANIFEST))
    exp_summary = summary_rows(records)
    problems += compare(records, extract_docx(os.path.join(OUT_DIR, WORD)), "word")
    portal_recs, portal_summary = extract_portal(os.path.join(OUT_DIR, PORTAL))
    problems += compare(records, portal_recs, "portal")
    problems += compare_summary(exp_summary, extract_docx_summary(os.path.join(OUT_DIR, WORD)), "word")
    problems += compare_summary(exp_summary, portal_summary, "portal")
    if man.get("records_digest") != records_digest(records):
        problems.append("manifest: records_digest stale against the pinned sources")
    for rel, pin in (man.get("pins") or {}).items():
        if pin.get("sha256") != sha256_path(rel):
            problems.append(f"manifest: pin {rel} sha256 stale")
    for name, sha in (man.get("artifacts") or {}).items():
        if sha256_path(os.path.join("data", "packet", name)) != sha:
            problems.append(f"manifest: artifact {name} sha256 stale (rebuild and recommit)")
    if man.get("counts") != stats:
        problems.append("manifest: counts stale")
    if (man.get("checks") or {}).get("tier2_rederivation") != content_checks["tier2_rederivation"]:
        problems.append("manifest: tier-2 re-derivation receipt stale")
    if content_checks["tier2_rederivation"]["mismatches"]:
        problems.append("tier 2 differs from " + TIER2_SRC + ": "
                        + "; ".join(content_checks["tier2_rederivation"]["mismatches"]))
    md_recs = extract_md(os.path.join(OUT_DIR, WORD_MD))
    problems += compare(records, md_recs, "markdown")
    if problems:
        for p in problems:
            print("FAIL " + p)
        return 1
    print(f"PASS: {len(records)} records parity across word/portal/canonical; pins current")
    return 0


def cmd_selftest():
    records, stats, _, _ = build_records()
    os.makedirs(OUT_DIR, exist_ok=True)
    tmp_docx = os.path.join(OUT_DIR, "_selftest.docx")
    build_docx(records, stats, staleness_pins(), tmp_docx)
    normalize_docx(tmp_docx)
    built = extract_docx(tmp_docx)
    problems_pos = compare(records, built, "word")

    # control 0: the Word build must be byte-reproducible, else no checksum can pin it
    tmp_docx2 = os.path.join(OUT_DIR, "_selftest2.docx")
    build_docx(records, stats, staleness_pins(), tmp_docx2)
    normalize_docx(tmp_docx2)
    with open(tmp_docx, "rb") as fh:
        bytes1 = fh.read()
    with open(tmp_docx2, "rb") as fh:
        bytes2 = fh.read()
    determinism = hashlib.sha256(bytes1).hexdigest() == hashlib.sha256(bytes2).hexdigest()
    os.remove(tmp_docx)
    os.remove(tmp_docx2)

    # control 0b (H9008): the zip host byte must be pinned. Two builds on ONE
    # box share the platform default, so control 0 cannot see this drift; off
    # Windows the default is 3 and a rebuild stops matching a Windows-built
    # artifact. Same-build determinism is not cross-platform reproducibility.
    import io
    import zipfile
    with zipfile.ZipFile(io.BytesIO(bytes1)) as z:
        hosts = sorted({i.create_system for i in z.infolist()})
    host_pinned = hosts == [0]

    # negative control 1: mutated note text must be caught
    mutated = json.loads(json.dumps(records))
    mutated[0]["tier2"] = mutated[0]["tier2"] + " XX"
    neg_text = compare(mutated, built, "word")
    # negative control 2: mutated status must be caught
    mutated2 = json.loads(json.dumps(records))
    mutated2[5]["status_kostina"] = "согласовано"
    neg_status = compare(mutated2, built, "word")
    # negative control 3: dropped record must be caught
    neg_drop = compare(records, built[1:], "word")
    # negative control 5: a flipped status in the at-a-glance summary must be caught
    tmp_summary = [list(r) for r in summary_rows(records)]
    tmp_summary[3][5] = "согласовано"
    neg_summary = compare_summary(summary_rows(records), tmp_summary, "portal")
    # negative control 4: malformed record id must be caught
    mutated3 = json.loads(json.dumps(built))
    mutated3[2]["id"] = "sundara1/leonov/comment_9_9"
    neg_id = compare(records, mutated3, "word")

    ok = ((not problems_pos) and neg_text and neg_status and neg_drop and neg_id
          and neg_summary and determinism and host_pinned)
    print(f"positive control (unmutated build): {'PASS' if not problems_pos else 'FAIL'}")
    print(f"control determinism (docx bytes): {'PASS' if determinism else 'FAIL'}")
    print(f"control host byte (zip create_system): "
          f"{'PASS' if host_pinned else 'FAIL'} — hosts={hosts}")
    print(f"negative control text:   {'PASS' if neg_text else 'FAIL'} — {neg_text[:1]}")
    print(f"negative control status: {'PASS' if neg_status else 'FAIL'} — {neg_status[:1]}")
    print(f"negative control drop:   {'PASS' if neg_drop else 'FAIL'} — {neg_drop[:1]}")
    print(f"negative control id:     {'PASS' if neg_id else 'FAIL'} — {neg_id[:1]}")
    print(f"negative control summary:{'PASS' if neg_summary else 'FAIL'} — {neg_summary[:1]}")
    return 0 if ok else 1


def cmd_verify_upstream(clone):
    local = sha256_path(CANON)
    up = os.path.join(clone, CANON)
    if not os.path.exists(up):
        print(f"FAIL: {CANON} absent in {clone}")
        return 1
    with open(up, "rb") as fh:
        remote = hashlib.sha256(fh.read()).hexdigest()
    rev = subprocess.run(["git", "-C", clone, "rev-parse", "HEAD"],
                         capture_output=True, text=True).stdout.strip()
    ok = local == remote
    print(f"{UPSTREAM}@{rev[:12]} {remote} vs local {local} -> {'IDENTICAL' if ok else 'DIFFERS'}")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--verify-upstream", metavar="CLONE")
    args = ap.parse_args()
    if args.verify_upstream:
        return cmd_verify_upstream(args.verify_upstream)
    if args.check:
        return cmd_check()
    if args.selftest:
        return cmd_selftest()
    return cmd_build()


if __name__ == "__main__":
    sys.exit(main())
