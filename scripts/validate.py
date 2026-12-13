#!/usr/bin/env python3
"""
validate.py — CI validation for CommentaryStrategies.
Checks all text files for forbidden strings and structural rules.
Exit code 0 = pass, 1 = fail.

Performance shape (behaviour-preserving fast path):
- the file set comes from `git ls-files` (tracked + untracked, not ignored)
  instead of an `rglob` walk over the whole tree;
- each file is read and decoded exactly once (the HTML structural check
  reuses the same text instead of re-reading the file);
- line numbers come from bisecting precomputed newline offsets instead of
  slicing/counting the whole text per match (patterns must stay separate
  passes — pattern 4 contains pattern 1, so a combined regex would drop
  the overlapping hit).
"""
import bisect
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent

FORBIDDEN = [
    # (regex_pattern, human_readable_description)
    (r'М\.\s*:\s*Наука,\s*2022',          'Леонов 2022 том не существует'),
    (r'Парибок[аоу]',                      'Неверное склонение: должно быть «Парибка»'),
    (r'Goldman.*М\.\s*:\s*Наука',          'Смешение Goldman с русским изданием'),
    (r'М\.\s*:\s*Наука,\s*2022.*[Лл]еонов|[Лл]еонов.*М\.\s*:\s*Наука,\s*2022',
                                           'Леонов + 2022 в одной строке'),
]

# Precompiled per pattern. A single combined regex is NOT equivalent here:
# overlapping matches matter (pattern 4 contains pattern 1's text, and the
# old code reported both) and a combined finditer consumes the overlap.
_COMPILED = [(re.compile(p), desc) for p, desc in FORBIDDEN]

EXTENSIONS = {'.html', '.md', '.txt', '.json', '.py'}


def _line_starts(text: str) -> list[int]:
    return [0] + [m.end() for m in re.finditer('\n', text)]


def check_text(path: Path, text: str) -> list[str]:
    errors = []
    starts = _line_starts(text)
    for pattern, desc in _COMPILED:
        for m in pattern.finditer(text):
            line_num = bisect.bisect_right(starts, m.start())
            errors.append(f'{path}:{line_num}: [{desc}] -> "{m.group()}"')
    return errors


def validate_html_structure(path: Path, text: str) -> list[str]:
    """Ensures analytical HTML files use the new design system."""
    errors = []
    # Skip index.html and internal templates if any
    if path.name == 'index.html' or 'old' in path.name.lower():
        return []

    # Skip primary source directories
    if 'mahabharata-nilakantha' in path.parts or 'ramayana-leonov' in path.parts:
        return []

    # 1. Check for CSS link
    if 'css/commentary.css' not in text:
        errors.append(f'{path}: Missing link to "css/commentary.css"')

    # 2. Check for breadcrumb (analytical reports should have one)
    if 'breadcrumb' not in text and 'аналитика' in text.lower():
        errors.append(f'{path}: Missing breadcrumb navigation')

    # 3. Check for main container
    if '<main class="container">' not in text:
        errors.append(f'{path}: Missing <main class="container"> wrapper')

    return errors


def _repo_files() -> list[Path]:
    """Tracked + untracked (not ignored) files, from git — no tree walk."""
    try:
        out = subprocess.check_output(
            ['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
            cwd=ROOT,
        )
    except Exception:
        return sorted(
            p for p in ROOT.rglob('*')
            if p.is_file() and p.suffix.lower() in EXTENSIONS
        )
    return [ROOT / rel for rel in out.decode('utf-8').split('\0') if rel]


def main():
    # `review/` holds gitignored vote sheets built by the org's shared emitter
    # (csl_pyutil.render_review_sheet). Those are self-contained by design — no
    # external stylesheet, their own shell — so the design-system check below
    # would fail every one of them. CI never sees the folder; this keeps a local
    # `validate.py` run from flagging an artifact this repo does not own the
    # markup for.
    skip_dirs = {'.git', '__pycache__', '.pytest_cache', 'node_modules', 'test-results',
                 'playwright-report', 'archive', 'review', 'महाभारत_files',
                 'Рамаяна. Книга 5. Сундараканда_files'}
    # Rule-definition docs must quote the forbidden strings in order to define them —
    # don't let the validator flag its own rulebook.
    skip_files = {'CLAUDE.md'}
    all_errors = []
    checked = 0
    for rel_path in _repo_files():
        parts = rel_path.relative_to(ROOT).parts
        if any(part in skip_dirs for part in parts):
            continue
        if rel_path.name in skip_files:
            continue
        if rel_path.suffix.lower() not in EXTENSIONS:
            continue

        try:
            text = rel_path.read_text(encoding='utf-8', errors='replace')
        except Exception as e:
            all_errors.append(f'{rel_path}: read error: {e}')
            continue

        # Standard content checks
        all_errors.extend(check_text(rel_path, text))

        # HTML Structural checks (same in-memory text, no second read)
        if rel_path.suffix.lower() == '.html':
            all_errors.extend(validate_html_structure(rel_path, text))

        checked += 1

    print(f'Checked {checked} files.')
    if all_errors:
        print(f'\n[ERROR] {len(all_errors)} error(s) found:\n')
        sys.stdout.flush()
        for e in all_errors:
            print(' ', e)
        sys.exit(1)
    else:
        print('[PASS] All checks passed.')
        sys.exit(0)


if __name__ == '__main__':
    main()
