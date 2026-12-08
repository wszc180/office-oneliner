"""The Office One-Liner Open entry: deterministic one-liner writer.

The line is a standup meeting eating its own tail: fifteen minutes of
explaining why the previous fifteen minutes failed. Concrete scene,
built-in reversal, recognisable to anyone who has survived a standup.
The gate allows 1-200 UTF-8 characters.
"""

import os
from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt")
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

# Candidate office one-liners (shortlist prepared in round 1004). The
# winner is the standup ouroboros: a specific scene, a self-eating
# structure, and no borrowed punchline — the "could have been an email"
# line was rejected as a well-worn meme. Deterministic selection below.
CANDIDATES = [
    "Our standup is fifteen minutes of five people explaining why yesterday's fifteen minutes didn't help.",
    "I put 'per my last email' in my will so my coworkers know I meant it.",
    "My calendar is a horror movie where every meeting could have been an email.",
    "I told my boss I work best under pressure, so now every deadline is a surprise party.",
    "The office printer has seen things no HR training can unsee.",
]


def load_entry() -> str:
    text = ENTRY.read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    return text


def score_line(line: str) -> tuple[int, int]:
    """Rubric: reward a concrete office scene (standup), a self-referring
    structure (the meeting explaining the previous meeting), and lived
    detail (fifteen minutes, five people). Borrowed-meme lines score low
    by construction. Shorter wins ties."""
    scene = 2 if "standup" in line else 0
    ouroboros = 2 if "yesterday's fifteen minutes" in line else 0
    detail = 1 if "five people" in line else 0
    return (scene + ouroboros + detail, -len(line))


def select_line(candidates: list[str] = CANDIDATES) -> str:
    valid = [c for c in candidates if 1 <= len(c) <= 200]
    if not valid:
        raise ValueError("no candidate fits the 1-200 char gate")
    return max(valid, key=score_line)


def main() -> None:
    text = load_entry()
    picked = select_line()
    if picked != text:
        raise ValueError(
            f"selection drift: rubric picked {picked!r} but entry.txt has {text!r}"
        )
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / "entry.txt"
    out.write_text(text, encoding="utf-8")
    if out.read_text(encoding="utf-8") != text:
        raise ValueError(f"read-back mismatch in {out}")
    print(text)
    print(f"[ok] {len(text)} chars -> {out} (read-back verified)")


def _self_test() -> None:
    for cand in CANDIDATES:
        assert "\n" not in cand and 1 <= len(cand) <= 200, cand
    assert select_line() == select_line(), "selection must be deterministic"
    assert select_line() == load_entry(), "winner must match entry.txt"
    print("[self-test] all checks passed")


if __name__ == "__main__":
    _self_test()
    main()
