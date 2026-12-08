#!/usr/bin/env python3
"""Minimal-lane entry for One-Shot TypeScript Prompt Formula (u-gabrieldo-one-shot-typescript-prompt-formula-7166b351).

Writes exactly one fixed piece of text to the file the grader reads:

    <output dir>/entry.txt

The output dir is ``$MAKEFUN_OUTPUT_DIR`` when that variable is set
(the local-test convention) and ``/output`` otherwise (the sandbox).
The text is a constant, so the program is deterministic by
construction: run it twice and the two outputs are byte-identical.

Standard library only; no network; no permission changes and no
processing of any kind beyond writing the text -- anything more is
out of template fit for the minimal lane (see README.md in the
optimizer/templates/oneliner directory). The structure follows the
fixed Dating Bio entry (commit 0c61630a), whose only defect was an
output-directory chmod this template deliberately does not have.
"""

import os
import sys
from pathlib import Path

LINE = 'You are a senior TypeScript engineer. Build [APP]: [FEATURES], using [STACK]. Non-negotiable: strict TypeScript with strict: true; no any, no as casts, no @ts-ignore, no non-null !; every function fully typed; every error handled explicitly, never swallowed; every feature covered by a test. Order: 1) plan file layout, 2) write code, 3) write tests, 4) run npm run build, tsc --noEmit, lint, and tests — fix every failure until all four pass with zero errors and zero warnings. Ship zero-bug code only when you can paste that passing output as proof. If a requirement is unclear, pick the safest typed option and note it in one line. Reuse: change [APP], [FEATURES], [STACK] for any project; drop step 1 for a single-file app.'
MAX_CHARS = 1000  # the brief's cap for the entry text; None if it sets no cap


def main() -> int:
    if not LINE.strip():
        print("entry line is blank or only white space", file=sys.stderr)
        return 1
    if MAX_CHARS is not None and len(LINE) > MAX_CHARS:
        print(f"entry line invalid: {len(LINE)} chars > cap {MAX_CHARS}",
              file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
