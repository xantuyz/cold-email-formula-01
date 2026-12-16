#!/usr/bin/env python3
"""Write the cold email formula entry text."""

import os
import sys
from pathlib import Path

FORMULA = """SUBJECTS (pick one):
1. [company] + [pain it creates]
2. Quick idea for [team it affects]
3. After [recent change you saw]?
4. How [company] handles [pain it creates]

EMAIL:
Hi [first name],

Saw [recent change you saw] at [company]. That usually means more [pain it creates] landing on [team it affects], often at the worst possible time.

We help teams cut that [pain it creates] and get [result your product gives], without extra headcount or a big change to how you work now.

Want me to send a short note on how it would work for [company]? A simple yes is enough. If it is not relevant, say no and I will close the loop.

Thanks,
[your name]

FOLLOW-UP (reply in the same thread, 3 days later):
Hi [first name], one more thought: even if [pain it creates] only shows up now and then, it tends to cost the most when everyone is already stretched. Happy to send the short version, or close the loop if the timing is off. Which suits you?
"""


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path("/output")


def main() -> None:
    if not 1 <= len(FORMULA) <= 1000:
        raise SystemExit(f"formula length {len(FORMULA)} outside 1-1000")
    if FORMULA.count("[") != FORMULA.count("]"):
        raise SystemExit("unbalanced placeholder brackets")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
