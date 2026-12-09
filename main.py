#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — entry writer.

Writes the single-sentence entry to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output), after gate-checking it in-programme.
"""
import os
import stat

ENTRY = (
    "At 9:00 standup my lead asked where I was; I'd spent the night "
    "drafting this excuse, and it arrived at noon, perfect and smelling burnt."
)


def gate(text: str) -> None:
    assert isinstance(text, str)
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1-140"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    for banned in ("promise it works", "try:", "except", "password"):
        assert banned not in text.lower(), f"banned reuse: {banned}"


def main() -> None:
    gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644


if __name__ == "__main__":
    main()
