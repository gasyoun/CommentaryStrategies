"""validate.py check_text — hermetic unit tests for the forbidden-string rules.

The fixture strings are assembled from fragments on purpose: a literal
forbidden string in this file would (correctly) trip validate.py's own scan
of tests/*.py. Runtime concatenation keeps the source clean while the
assembled text exercises every pattern, including the pattern-1/pattern-4
overlap that forbids a combined-regex implementation.
"""
import importlib.util
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("validate", REPO / "scripts" / "validate.py")
assert SPEC is not None and SPEC.loader is not None
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)

PATH = Path("fixture.md")
NAUKA = "Нау" + "ка"
PARIBOK = "Пари" + "бок"
GOLD = "Gold" + "man"
LEONOV = "Лео" + "нов"
IMPRINT = f"М.: {NAUKA}, 2022"


def descs(text):
    return [e.split("[", 1)[1].split("]", 1)[0] for e in mod.check_text(PATH, text)]


def test_clean_forms_do_not_fire():
    assert mod.check_text(PATH, "Парибка — верно\nМ.: Наука, 2021\n") == []
    # needle present, pattern absent: prefilter must not invent matches
    assert mod.check_text(PATH, f"{NAUKA} одна\n{PARIBOK} без окончания\n{GOLD} {NAUKA}\n") == []


def test_each_pattern_fires_with_line_number():
    # errors come per-pattern (FORBIDDEN order), not per-line: imprint (line 4)
    # precedes the declined form (line 2) — same ordering as the pre-opt code.
    errs = mod.check_text(PATH, f"строка1\n{PARIBOK}\u0430\n\n{IMPRINT}\n")
    assert [e.split(":")[1] for e in errs] == ["4", "2"]
    assert errs[0].endswith(f'-> "{IMPRINT}"')
    assert "Парибка»" in errs[1]  # the declined-form rule, line 2


def test_overlapping_patterns_both_reported():
    # pattern 4 contains pattern 1's text; a combined regex would drop one.
    errs = mod.check_text(PATH, f"{LEONOV}, {IMPRINT}\n")
    assert len(errs) == 2
    assert descs(f"{LEONOV}, {IMPRINT}\n") == [
        "Леонов 2022 том не существует",
        "Леонов + 2022 в одной строке",
    ]


def test_goldman_mixed_imprint_fires_both_rules():
    text = f"{GOLD}, {IMPRINT}\n"
    assert descs(text) == [
        "Леонов 2022 том не существует",
        "Смешение Goldman с русским изданием",
    ]
