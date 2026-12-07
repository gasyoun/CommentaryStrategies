#!/usr/bin/env python3
"""H8808 — Word ↔ portal ↔ manifest parity checker (ID, text, status per record).

Independent of the builder on purpose: it re-parses the committed Word XML with
``zipfile`` + ``xml.etree`` and the portal HTML with ``html.parser`` instead of
reusing the renderer's own helpers, so a renderer bug cannot vouch for itself.

Contract (Q72, Q75):

  * every record appears once in the Word packet and once on the portal;
  * the eleven fields (ID, verse, Sanskrit, translation, tier 1, tier 2,
    sources, variants, Leonov status, Kostina status, change class) are equal
    byte-for-byte in the Word packet, the portal and manifest.json;
  * no record is missing on either side and no extra record appears.

Exit 0 when all three agree. Any divergence exits 1 and names the record and
field. ``--selftest`` runs the positive control (committed pair passes) and the
three negative controls (mutated portal, mutated Word, mutated manifest — each
must fail); it exits 1 unless every control behaves as declared.

Usage:
    python scripts/check_h8808_packet_parity.py [--dir DIR] [--json]
    python scripts/check_h8808_packet_parity.py --selftest
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import subprocess
import zipfile
from html.parser import HTMLParser
from xml.etree import ElementTree

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
DEFAULT_DIR = os.path.join(REPO, "data", "review_packet", "h8808")
DOCX_NAME = "H8808_Sundara_1-20_review_packet.docx"
HTML_NAME = "H8808_sundara_1-20_portal.html"
MANIFEST_NAME = "manifest.json"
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
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
HEADING = re.compile(r"^\d+\. .+ · (sundara1:\d+\.\d+\.\d+)$")


# ------------------------------------------------------------------ Word side
def docx_records(path):
    with zipfile.ZipFile(path) as zf:
        root = ElementTree.fromstring(zf.read("word/document.xml"))
    records, current = [], None
    for para in root.iter(W + "p"):
        text = "".join(node.text or "" for node in para.iter(W + "t"))
        if not text.strip():
            continue
        heading = HEADING.match(text)
        if heading:
            current = {"id": heading.group(1), "fields": []}
            records.append(current)
            continue
        if current is None:
            continue
        for label in LABELS:
            prefix = f"{label}: "
            if text.startswith(prefix):
                current["fields"].append([label, text[len(prefix):]])
                break
    return records


# ---------------------------------------------------------------- portal side
class _Portal(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.records = []
        self._in_section = False
        self._in_row = False
        self._in_th = False
        self._in_td = False
        self._row = None
        self._cell = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "section" and attrs.get("id", "").startswith("sundara1:"):
            self.records.append({"id": attrs["id"], "fields": []})
            self._in_section = True
        elif self._in_section and tag == "tr" and attrs.get("data-field"):
            self._row = {"label_attr": attrs["data-field"], "th": None, "td": None}
            self._in_row = True
        elif self._in_row and tag == "th":
            self._in_th, self._cell = True, []
        elif self._in_row and tag == "td":
            self._in_td, self._cell = True, []

    def handle_data(self, data):
        if (self._in_th or self._in_td) and self._cell is not None:
            self._cell.append(data)

    def handle_endtag(self, tag):
        if tag == "section":
            self._in_section = False
        elif tag == "th" and self._in_th:
            self._row["th"] = "".join(self._cell)
            self._in_th = False
        elif tag == "td" and self._in_td:
            self._row["td"] = "".join(self._cell)
            self._in_td = False
        elif tag == "tr" and self._in_row:
            self.records[-1]["fields"].append(
                [self._row["label_attr"], self._row["td"]]
            )
            self._in_row = False


def html_records(path):
    parser = _Portal()
    with open(path, encoding="utf-8") as fh:
        parser.feed(fh.read())
    return parser.records


# ------------------------------------------------------------------ compare
def load_manifest(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def manifest_records(manifest):
    return [
        {"id": rec["record_id"], "fields": [list(f) for f in rec["fields"]]}
        for rec in manifest["records"]
    ]


def compare(manifest_recs, docx_recs, html_recs):
    """Return a list of human-readable divergences (empty = parity holds)."""
    problems = []
    for name, recs in (("Word", docx_recs), ("portal", html_recs)):
        if len(recs) != len(manifest_recs):
            problems.append(
                f"{name}: {len(recs)} records, manifest has {len(manifest_recs)}"
            )
    for idx, expected in enumerate(manifest_recs):
        for name, recs in (("Word", docx_recs), ("portal", html_recs)):
            if idx >= len(recs):
                problems.append(f"{name}: record {expected['id']} missing")
                continue
            got = recs[idx]
            if got["id"] != expected["id"]:
                problems.append(
                    f"{name}: record #{idx + 1} id {got['id']} != {expected['id']}"
                )
                continue
            labels = [f[0] for f in got["fields"]]
            if labels != LABELS:
                problems.append(f"{name}: {expected['id']} field order {labels} != LABELS")
                continue
            for (label, want), (_, have) in zip(expected["fields"], got["fields"]):
                if want != have:
                    problems.append(
                        f"{name}: {expected['id']} field «{label}» differs\n"
                        f"    manifest: {want}\n    {name}: {have}"
                    )
                    break
    return problems


def field_digest(manifest_recs):
    blob = json.dumps(manifest_recs, ensure_ascii=False, sort_keys=True).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()


def run(directory):
    manifest = load_manifest(os.path.join(directory, MANIFEST_NAME))
    expected = manifest_records(manifest)
    docx_recs = docx_records(os.path.join(directory, DOCX_NAME))
    html_recs = html_records(os.path.join(directory, HTML_NAME))
    problems = compare(expected, docx_recs, html_recs)
    summary = {
        "records": len(expected),
        "fields_per_record": len(LABELS),
        "docx_records": len(docx_recs),
        "html_records": len(html_recs),
        "fields_digest": field_digest(expected),
        "problems": problems,
        "ok": not problems,
    }
    return summary


# ------------------------------------------------------- independent sample
NO_DIGITAL = "— (ожидаемый пробел: у Леонова/Костиной нет примечания к этой строфе)"


def _norm(text):
    return re.sub(r"\s+", " ", str(text or "")).strip()


def canonical_sample(directory, canonical_repo, picks=(0, 9, 19)):
    """Re-read the pinned stanzas from the canonical repository itself."""
    manifest = load_manifest(os.path.join(directory, MANIFEST_NAME))
    rows = []
    if not canonical_repo or not os.path.isdir(canonical_repo):
        return {"state": "not-probed", "rows": rows}
    head = subprocess.run(
        ["git", "-C", canonical_repo, "rev-parse", "origin/main"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    blob = subprocess.run(
        ["git", "-C", canonical_repo, "show", f"{head}:data/sundara1_pilot_c3_20.json"],
        capture_output=True, check=True,
    ).stdout
    verses = {v["urn"].rsplit(":", 1)[-1]: v for v in json.loads(blob)["verses"]}
    for idx in picks:
        rec = manifest["records"][idx]
        verse = verses.get(rec["verse_id"], {})
        tier2 = _norm(verse.get("tier2_digital_note")) or NO_DIGITAL
        rows.append({
            "record_id": rec["record_id"],
            "sanskrit_ok": _norm(verse.get("sanskrit_iast")) == rec["texts"]["sanskrit_iast"],
            "tier2_ok": tier2 == rec["texts"]["tier2_digital"],
        })
    return {
        "state": "verified",
        "commit": head,
        "blob_sha256": hashlib.sha256(blob).hexdigest(),
        "rows": rows,
    }


# ------------------------------------------------------------------- receipt
def write_receipt(directory, path, canonical_repo, stamp):
    manifest = load_manifest(os.path.join(directory, MANIFEST_NAME))
    summary = run(directory)
    controls = selftest(directory)
    sample = canonical_sample(directory, canonical_repo)
    day = stamp[:10]
    dd, mm, yyyy = day[8:10], day[5:7], day[0:4]
    pins = manifest["pins"]
    scope = manifest["scope"]
    docx_sha = manifest["outputs"][DOCX_NAME]["sha256"]
    html_sha = manifest["outputs"][HTML_NAME]["sha256"]
    lines = []
    add = lines.append
    add("# H8808 — Sundara 1.1–1.20 · квитанция паритета Word ↔ портал ↔ манифест")
    add("")
    add(f"_Created: {dd}-{mm}-{yyyy} · Last updated: {dd}-{mm}-{yyyy}_")
    add("")
    add("Сгенерировано `scripts/check_h8808_packet_parity.py --receipt`. "
        "Пакет — `scripts/build_h8808_sundara_review_packet.py`.")
    add("")
    add("## Пины (Q75)")
    add("")
    add(f"- канон `{pins['canonical']['repo']}`: `{pins['canonical'].get('commit', '—')}`"
        f" — файл `{pins['canonical']['file']}` последним изменён в"
        f" `{pins['canonical'].get('file_commit', '—')}` ({pins['canonical'].get('file_commit_date', '—')})")
    add(f"- вендорная копия `{pins['vendored']['repo']}`: `{pins['vendored']['commit']}`"
        f" (worktree head `{pins['vendored']['worktree_head']}`)")
    add(f"- `data/sundara1_pilot_c3_20.json`: `{pins['sources'][0]['sha256']}` "
        f"({pins['sources'][0]['bytes']} Б), совпадает с каноном" if
        pins["canonical"].get("sha256") == pins["sources"][0]["sha256"] else
        f"- `data/sundara1_pilot_c3_20.json`: `{pins['sources'][0]['sha256']}`")
    add("")
    add("Источники, вошедшие в пакет (sha256):")
    add("")
    add("| файл | sha256 | байт |")
    add("|---|---|---|")
    for src in pins["sources"]:
        add(f"| `{src['path']}` | `{src['sha256']}` | {src['bytes']} |")
    add("")
    add("## Паритет ID, текста и статуса (Q72)")
    add("")
    add(f"- записей: **{summary['records']}**, полей на запись: **{summary['fields_per_record']}**;")
    add(f"- в Word: {summary['docx_records']}, на портале: {summary['html_records']};")
    add(f"- дайджест полей (sha256 от всех записей манифеста): `{summary['fields_digest']}`;")
    add(f"- расхождений: **{len(summary['problems'])}**; вердикт: "
        + ("**ПАРИТЕТ ТОЧНЫЙ**" if summary["ok"] else "**РАСХОЖДЕНИЕ**"))
    add("")
    add("Контрольные суммы доставленных видов: Word "
        f"`{docx_sha}` · портал `{html_sha}`.")
    add("")
    add("## Контроли")
    add("")
    add("| контроль | результат |")
    add("|---|---|")
    for name, ok in controls:
        add(f"| {name} | {'PASS' if ok else 'FAIL'} |")
    add("")
    add("## Независимая выборка пинов")
    add("")
    if sample["state"] == "verified":
        add(f"Канон перечитан из `{pins['canonical']['repo']}` `{sample['commit']}`; "
            f"sha256 блоба `{sample['blob_sha256']}`.")
        add("")
        add("| запись | санскрит = канон | ярус 2 = канон |")
        add("|---|---|---|")
        for row in sample["rows"]:
            add(f"| `{row['record_id']}` | {'да' if row['sanskrit_ok'] else 'НЕТ'} | "
                f"{'да' if row['tier2_ok'] else 'НЕТ'} |")
        add("")
        add("Выборка детерминирована (первая, средняя и последняя записи пакета) — "
            "её можно перегнать в любой сессии.")
    else:
        add("Канон не пробовался в этом прогоне: передайте `--canonical-repo`.")
    add("")
    add("## Классификация изменений (Q62)")
    add("")
    add("| класс | записей |")
    add("|---|---|")
    for cls, count in manifest["classification_counts"].items():
        add(f"| `{cls}` | {count} |")
    add("")
    add(f"Объём: {scope['records']} строф · ярус 2 у {scope['tier2_notes']} · "
        f"ожидаемых пробелов {scope['tier2_expected_gaps']} · печатных глосс "
        f"{scope['tier1_print']} (новые: {', '.join(str(n) for n in scope['tier1_new'])}; "
        f"унаследованные: {', '.join(str(n) for n in scope['tier1_inherited'])}).")
    add("")
    add("## Статусы рецензентов")
    add("")
    add(f"- Леонов: решения записаны для {scope['stanzas_with_upstream_verdict']} из 20 строф "
        f"({scope['gate_decisions_available']} решений по аппарату песни 1, все от 2026-07-11). "
        "Эти решения покрывают аппарат, а не строки пилота — в пакете они показаны как "
        "«принято выше по конвейеру», а сама строка остаётся предложенной (Q63).")
    add(f"- Костина: решений по примечаниям нет ({scope['stanzas_with_kostina_verdict']}); "
        "есть замечания уровня страницы (`votes/sarga.md`, 19 пунктов, разбор "
        "`docs/SUNDARA_BALLOT_REVIEW_RESPONSE_SARGA01.md`). Позиция явно открыта (Q64, Q66).")
    add("")
    add("## Гейты и что не входит")
    add("")
    add(f"- Ревью: `{manifest['gates']['review']}` — пилот не опубликован.")
    add(f"- Публикация: {manifest['gates']['publication']} — права и цитирование проверяются "
        "до любого публичного экземпляра; сейчас их нет.")
    add(f"- Полный том LP: {manifest['gates']['lp_volume']}")
    add("- Голдменовская сверка и редакторский проход по лексике остаются отдельными "
        "работами (votes/sarga.md, пункты 4 и 19), пакет их не подменяет.")
    add("")
    add("## Воспроизведение")
    add("")
    add("```bash")
    add("python scripts/build_h8808_sundara_review_packet.py --check")
    add("python scripts/check_h8808_packet_parity.py")
    add("python scripts/check_h8808_packet_parity.py --selftest")
    add("```")
    add("")
    add("_Dr. Mārcis Gasūns_")
    add("")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    return summary, controls, sample


# ----------------------------------------------------------------- selftest
def _mutate_html(src, dst):
    text = open(src, encoding="utf-8").read()
    marker = "<td>"
    idx = text.index("<td>") + len(marker)
    text = text[:idx] + "ИСКАЖЕНО " + text[idx:]
    open(dst, "w", encoding="utf-8", newline="\n").write(text)


def _mutate_docx(src, dst):
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/document.xml":
                data = data.replace(
                    b"<w:t>sundara1:5.1.1</w:t>", b"<w:t>sundara1:5.1.1X</w:t>", 1
                )
            zout.writestr(item, data)


def _mutate_manifest(src, dst):
    manifest = json.load(open(src, encoding="utf-8"))
    manifest["records"][0]["fields"][8][1] = "статус подменён"
    json.dump(manifest, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def selftest(directory):
    controls = []

    base = run(directory)
    controls.append(("положительный контроль (закоммиченная пара)", base["ok"] is True))

    tmp = tempfile.mkdtemp(prefix="h8808-parity-")
    try:
        # negative 1 — mutated portal
        case = os.path.join(tmp, "html")
        shutil.copytree(directory, case)
        _mutate_html(os.path.join(directory, HTML_NAME), os.path.join(case, HTML_NAME))
        controls.append(("подмена текста портала отклонена", run(case)["ok"] is False))

        # negative 2 — mutated Word
        case = os.path.join(tmp, "docx")
        shutil.copytree(directory, case)
        _mutate_docx(os.path.join(directory, DOCX_NAME), os.path.join(case, DOCX_NAME))
        result = run(case)
        controls.append(("подмена текста Word отклонена", result["ok"] is False))

        # negative 3 — mutated manifest status
        case = os.path.join(tmp, "manifest")
        shutil.copytree(directory, case)
        _mutate_manifest(
            os.path.join(directory, MANIFEST_NAME), os.path.join(case, MANIFEST_NAME)
        )
        controls.append(("подмена статуса в манифесте отклонена", run(case)["ok"] is False))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    return controls


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=DEFAULT_DIR)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--receipt", default=None)
    ap.add_argument("--canonical-repo", default=os.environ.get("SUNDARA_CANONICAL"))
    ap.add_argument("--stamp", default=None)
    args = ap.parse_args(argv)

    if args.receipt:
        from datetime import datetime, timezone
        stamp = args.stamp or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        summary, controls, sample = write_receipt(
            args.dir, args.receipt, args.canonical_repo, stamp
        )
        print(f"receipt: {args.receipt} (parity {'OK' if summary['ok'] else 'FAIL'}, "
              f"controls {sum(1 for _, ok in controls if ok)}/{len(controls)}, "
              f"sample {sample['state']})")
        return 0 if summary["ok"] and all(ok for _, ok in controls) else 1

    if args.selftest:
        controls = selftest(args.dir)
        for name, ok in controls:
            print(f"{'PASS' if ok else 'FAIL'}: {name}")
        verdict = all(ok for _, ok in controls)
        print("SELFTEST " + ("PASS" if verdict else "FAIL"))
        return 0 if verdict else 1

    summary = run(args.dir)
    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print(
            f"records: {summary['records']} × {summary['fields_per_record']} fields "
            f"(Word {summary['docx_records']}, portal {summary['html_records']})"
        )
        print(f"fields digest: {summary['fields_digest']}")
        if summary["problems"]:
            print(f"MISMATCHES: {len(summary['problems'])}")
            for problem in summary["problems"]:
                print("  " + problem)
        else:
            print("PARITY: exact on ID, text and status across Word, portal and manifest")
    return 0 if summary["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
