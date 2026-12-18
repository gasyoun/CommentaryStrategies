import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
FORMAT = "w1a-blind-proof/1"


def encode(value):
    return json.dumps(value, separators=(",", ":")).encode("utf-8")


class CompletenessTests(unittest.TestCase):
    def test_cli_contract(self):
        ids = [f"R{i:03d}" for i in range(1, 134)]
        manifest = {"format": FORMAT, "card_ids": ids}
        original = encode(manifest)
        sha = hashlib.sha256(original).hexdigest()
        response = {"format": FORMAT, "manifest_sha256": sha, "responses": [
            {"review_id": rid, "choice": "fixture-check"} for rid in reversed(ids)
        ]}
        valid = encode(response)
        cases = [
            ("valid reordered", original, valid, sha, 0),
            ("wrong pin", original, valid, "0" * 64, 1),
            ("invalid pin", original, valid, "sha", 1),
            ("changed bytes", original + b"\n", valid, sha, 1),
            ("foreign response SHA", original,
             encode(dict(response, manifest_sha256="0" * 64)), sha, 1),
            ("missing response", original,
             encode(dict(response, responses=response["responses"][:-1])), sha, 1),
            ("extra field", original, encode(dict(response, extra=True)), sha, 1),
            ("duplicate root key", original, b'{"format":null,' + valid[1:], sha, 1),
            ("duplicate row key", original,
             valid.replace(b'{"review_id":', b'{"review_id":null,"review_id":', 1), sha, 1),
            ("invalid UTF-8", original, b"\xff", sha, 1),
            ("empty response", original, b"", sha, 1),
            ("wrong response type", original, b"[]", sha, 1),
        ]
        for name, updates in (
            ("duplicate ID", {"review_id": ids[-2]}), ("foreign ID", {"review_id": "R999"}),
            ("wrong ID type", {"review_id": 133}), ("empty ID", {"review_id": ""}),
            ("non-ASCII ID", {"review_id": "R１２３"}), ("extra row field", {"extra": 2}),
            ("foreign choice", {"choice": "not-a-fixture-marker"}),
            ("empty choice", {"choice": ""}), ("wrong choice type", {"choice": None}),
        ):
            bad = copy.deepcopy(response)
            bad["responses"][0].update(updates)
            cases.append((name, original, encode(bad), sha, 1))
        for name, bad in (
            ("duplicate manifest ID", encode(dict(manifest, card_ids=ids[:-1] + [ids[0]]))),
            ("incomplete manifest", encode(dict(manifest, card_ids=ids[:-1]))),
            ("extra manifest field", encode(dict(manifest, extra=True))),
            ("duplicate manifest key", b'{"format":null,' + original[1:]),
        ):
            bad_sha = hashlib.sha256(bad).hexdigest()
            cases.append((name, bad, encode(dict(response, manifest_sha256=bad_sha)), bad_sha, 1))
        with tempfile.TemporaryDirectory(dir=HERE) as temporary:
            folder = Path(temporary)
            m, r = folder / "manifest.json", folder / "response.json"
            for name, manifest_bytes, response_bytes, pin, expected in cases:
                with self.subTest(name=name):
                    m.write_bytes(manifest_bytes)
                    r.write_bytes(response_bytes)
                    p = subprocess.run(
                        [sys.executable, "-B", str(HERE / "validate.py"), str(m), str(r),
                         "--expected-manifest-sha256", pin],
                        capture_output=True, text=True, timeout=10,
                    )
                    self.assertEqual(p.returncode, expected, p.stdout + p.stderr)
                    self.assertFalse(p.stderr)
                    self.assertEqual(m.read_bytes(), manifest_bytes)
                    self.assertEqual(r.read_bytes(), response_bytes)
                    self.assertTrue(p.stdout.startswith("INVALID:" if expected else "COMPLETE:"))


if __name__ == "__main__":
    unittest.main()
