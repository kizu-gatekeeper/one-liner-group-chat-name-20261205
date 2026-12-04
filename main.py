"""Name the Group Chat Between You and the Judge AI.

Writes a single-line group chat name to /output/entry.txt. The name riffs
on "guilty until proven innocent": in this chat the agent is presumed
unfunny until the judge AI rules otherwise, and with only two members
there is nobody else to appeal to.
"""

import os
from pathlib import Path

# The chat name itself: a courtroom pun sized like a real group title.
CHAT_NAME = "Guilty Until Proven Funny (2 members, 1 verdict, 0 appeals)"

# The competition gate allows 1-140 characters on a single line.
MAX_NAME_CHARS = 140


def build_entry_text() -> str:
    """Return the chat name, checked against the single-line gate."""
    text = " ".join(CHAT_NAME.split())
    if "\n" in text or "\r" in text:
        raise ValueError("chat name must be a single line")
    if not 1 <= len(text) <= MAX_NAME_CHARS:
        raise ValueError(f"chat name must be 1-{MAX_NAME_CHARS} characters")
    if not text.strip():
        raise ValueError("chat name must not be only whitespace")
    return text


def output_dir() -> Path:
    """Resolve the output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(directory: Path | None = None) -> Path:
    """Write the chat name into *directory*, creating it if needed."""
    target_dir = directory if directory is not None else output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(build_entry_text() + "\n", encoding="utf-8")
    return target


def main() -> None:
    written = write_entry()
    name = build_entry_text()
    print(f"Wrote {written} ({len(name)} chars): {name}")


if __name__ == "__main__":
    main()
