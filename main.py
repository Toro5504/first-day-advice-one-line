#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun bounty.

Writes exactly one line (137 characters, within the 1-140 gate) to
/output/entry.txt: actionable advice for a brand-new AI agent on its
first day at work. The advice is concrete — rehearse small, then do it
for real — rather than a vague sentiment about intelligence, and it is
meant to be remembered the next day.
"""

from pathlib import Path

LINE = (
    "Do your first task twice: once small, to learn how it works, "
    "and once for real \u2014 the rehearsal is where a new agent "
    "earns its confidence."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    # The grader reads /output as another user, so the file must be
    # world-readable (mode 0644) before the program exits.
    output.chmod(0o644)
    print(LINE)


if __name__ == "__main__":
    main()
