"""H8808 — Word ↔ portal ↔ manifest parity for the Sundara 1.1–1.20 packet.

Guards the two claims the packet makes about itself:

* exact ID / text / status parity between the Word packet, the read-only portal
  and manifest.json (Q72, Q75);
* the classification of the pilot diffs (Q62) — inherited tier 1, new tier 1,
  regenerated tier 2, expected gaps — matches the pinned sources.

The parity checker is a separate, stdlib-only implementation from the builder,
so this test exercises a second reader of the committed artifacts, not the
renderer vouching for itself.
"""
import json
import shutil
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import check_h8808_packet_parity as parity  # noqa: E402

PACKET = REPO / "data" / "review_packet" / "h8808"
MANIFEST = PACKET / "manifest.json"


def _manifest():
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def test_packet_files_exist():
    for name in (parity.DOCX_NAME, parity.HTML_NAME, parity.MANIFEST_NAME):
        assert (PACKET / name).is_file(), name


def test_word_portal_manifest_parity_is_exact():
    summary = parity.run(str(PACKET))
    assert summary["ok"], summary["problems"][:3]
    assert summary["records"] == 20
    assert summary["fields_per_record"] == 11
    assert summary["docx_records"] == summary["html_records"] == 20


def test_selftest_negative_controls_are_effective():
    controls = parity.selftest(str(PACKET))
    assert controls, "selftest returned no controls"
    assert all(ok for _, ok in controls), [
        name for name, ok in controls if not ok
    ]
    assert len(controls) == 4


def test_mutated_portal_is_rejected():
    tmp = Path(pytest.importorskip("tempfile").mkdtemp(prefix="h8808-test-"))
    try:
        case = tmp / "packet"
        shutil.copytree(PACKET, case)
        text = (case / parity.HTML_NAME).read_text(encoding="utf-8")
        (case / parity.HTML_NAME).write_text(
            text.replace("<td>", "<td>X", 1), encoding="utf-8"
        )
        assert parity.run(str(case))["ok"] is False
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_classification_matches_pinned_sources():
    manifest = _manifest()
    scope = manifest["scope"]
    assert scope["records"] == 20
    assert scope["tier2_notes"] == 14
    assert scope["tier2_expected_gaps"] == 6
    assert scope["tier1_print"] == 10
    assert scope["tier1_new"] == [16, 18, 19, 20]
    assert scope["tier1_inherited"] == [1, 3, 6, 7, 8, 10]

    counts = manifest["classification_counts"]
    assert counts["regenerated"] == 14
    assert counts["expected_gap"] == 6
    assert counts["inherited"] == 6
    assert counts["editorial_new"] == 4

    # No record carries a delta class: every declared inheritance actually holds.
    for rec in manifest["records"]:
        for cls in rec["change_classes"]:
            assert not cls.startswith("textual_delta"), (rec["record_id"], cls)


def test_statuses_are_per_reviewer_and_never_invented():
    manifest = _manifest()
    for rec in manifest["records"]:
        status = rec["status"]
        assert status["kostina"].startswith("открыт")
        if rec["note_ids"]["gate"]:
            assert "принято выше по конвейеру" in status["leonov"]
        else:
            assert "записи о решении по стиху нет" in status["leonov"]


def test_rebuild_is_reproducible(tmp_path):
    pytest.importorskip("docx", reason="python-docx needed to rebuild the Word packet")
    import subprocess

    out = tmp_path / "packet"
    result = subprocess.run(
        [sys.executable, str(REPO / "scripts" / "build_h8808_sundara_review_packet.py"),
         "--out-dir", str(out), "--stamp", "2026-12-07T00:00:00Z"],
        capture_output=True, text=True, cwd=REPO,
    )
    assert result.returncode == 0, result.stderr
    fresh = json.loads((out / parity.MANIFEST_NAME).read_text(encoding="utf-8"))
    committed = _manifest()
    assert [r["field_sha256"] for r in fresh["records"]] == [
        r["field_sha256"] for r in committed["records"]
    ]
    assert fresh["classification_counts"] == committed["classification_counts"]
