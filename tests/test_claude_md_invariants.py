"""Mechanically verifiable invariants promoted from CLAUDE.md."""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EXPECTED_AXES = {
    "axis_1_topic",
    "axis_2_kazansky",
    "axis_3_lakshana",
    "axis_4_paribok",
}


def test_no_fifth_analytical_axis() -> None:
    """Never add a 5th analytical axis without explicit permission."""
    schema_path = ROOT / "data" / "commentary_schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    axes = {k for k in schema["properties"] if k.startswith("axis_")}
    assert axes == EXPECTED_AXES, f"Analytical axes drifted: {sorted(axes)}"


def test_no_utf8_sig_in_code() -> None:
    """Use encoding='utf-8', never 'utf-8-sig'."""
    pattern = re.compile(r"utf-8-sig", re.IGNORECASE)
    offenders: list[str] = []
    for folder in ("scripts", "tests"):
        for path in (ROOT / folder).rglob("*.py"):
            if path == Path(__file__).resolve():
                continue
            text = path.read_text(encoding="utf-8")
            if pattern.search(text):
                offenders.append(str(path.relative_to(ROOT)))
    assert not offenders, f"utf-8-sig found in: {offenders}"


def test_no_utf8_bom_in_tracked_files() -> None:
    """Tracked text files must not carry a UTF-8 BOM."""
    out = subprocess.check_output(
        ["git", "ls-files"], cwd=ROOT, text=True, encoding="utf-8"
    )
    exts = (".py", ".json", ".yml", ".yaml", ".md")
    boms: list[str] = []
    for rel in out.splitlines():
        if not rel.endswith(exts):
            continue
        p = ROOT / rel
        # Read only the 3 BOM bytes — full reads of the 170 MB JSON corpus
        # made this one test ~90% of the suite's wall-clock.
        if p.is_file() and p.open("rb").read(3) == b"\xef\xbb\xbf":
            boms.append(rel)
    assert not boms, f"UTF-8 BOM found in: {boms}"
