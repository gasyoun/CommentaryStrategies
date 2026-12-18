"""Read-only completeness check for artificial W1a proof fixtures only."""
import argparse
import hashlib
import json
import re
from pathlib import Path

FORMAT = "w1a-blind-proof/1"
COUNT = 133
ID = re.compile(r"R[0-9]{3}")
SHA = re.compile(r"[0-9a-f]{64}")


class Invalid(ValueError):
    pass


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise Invalid("duplicate JSON key")
        result[key] = value
    return result


def nonstandard_constant(_):
    raise Invalid("nonstandard JSON constant")


def decode(data):
    return json.loads(
        data.decode("utf-8"), object_pairs_hook=unique_object,
        parse_constant=nonstandard_constant,
    )


def require(condition, reason):
    if not condition:
        raise Invalid(reason)


def shape(obj, keys):
    return isinstance(obj, dict) and obj.keys() == set(keys)


def valid_id(value):
    return isinstance(value, str) and ID.fullmatch(value) is not None


def validate(manifest, response, pinned_sha):
    require(SHA.fullmatch(pinned_sha), "invalid manifest SHA pin")
    digest = hashlib.sha256(manifest).hexdigest()
    require(pinned_sha == digest, "manifest bytes do not match SHA pin")
    m = decode(manifest)
    require(shape(m, ("format", "card_ids")) and m["format"] == FORMAT,
            "invalid manifest envelope")
    ids = m["card_ids"]
    require(isinstance(ids, list) and len(ids) == COUNT, "invalid manifest count")
    require(all(map(valid_id, ids)), "invalid manifest ID")
    expected = set(ids)
    require(len(expected) == COUNT, "duplicate manifest ID")

    r = decode(response)
    require(shape(r, ("format", "manifest_sha256", "responses")) and r["format"] == FORMAT,
            "invalid response envelope")
    require(r["manifest_sha256"] == digest, "response manifest SHA mismatch")
    rows = r["responses"]
    require(isinstance(rows, list) and len(rows) == COUNT, "invalid response count")
    seen = set()
    for row in rows:
        require(shape(row, ("review_id", "choice")), "invalid response row")
        rid = row["review_id"]
        require(valid_id(rid), "invalid response ID")
        require(rid in expected, "foreign response ID")
        require(rid not in seen, "duplicate response ID")
        require(row["choice"] == "fixture-check", "invalid fixture marker")
        seen.add(rid)
    require(seen == expected, "incomplete response coverage")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("response", type=Path)
    parser.add_argument("--expected-manifest-sha256", required=True)
    args = parser.parse_args(argv)
    try:
        validate(args.manifest.read_bytes(), args.response.read_bytes(),
                 args.expected_manifest_sha256)
    except Invalid as exc:
        print(f"INVALID: {exc}")
        return 1
    except (OSError, ValueError, RecursionError):
        print("INVALID: unreadable or malformed JSON input")
        return 1
    print("COMPLETE: 133 synthetic fixture markers")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
