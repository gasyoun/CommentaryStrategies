"""The local validator reports malformed JSON structure without a traceback."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    ("body", "diagnostic"),
    [
        (None, "submission must be a JSON object"),
        (
            {
                "schema_version": 1,
                "reviewer": "Костина",
                "sargas": [None] + [{"sarga": n} for n in range(2, 69)],
            },
            "sargas must be exactly ordered unique 1–68",
        ),
    ],
)
def test_validator_rejects_wrong_json_shape(tmp_path, body, diagnostic):
    source = Path(__file__).resolve().parents[1] / "scripts"
    script = tmp_path / "scripts" / "validate_apparatus_submission.py"
    script.parent.mkdir()
    shutil.copyfile(source / script.name, script)
    manifest = tmp_path / "data" / "apparatus" / "reviewer_manifest.json"
    manifest.parent.mkdir(parents=True)
    manifest.write_text("{}", encoding="utf-8")
    submission = tmp_path / "submission.json"
    submission.write_text(json.dumps(body), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(script), str(submission)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert result.returncode == 1
    assert result.stdout.strip() == f"FAIL: {diagnostic}"
    assert not result.stderr
