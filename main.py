"""Agent Motto Battle entry: one short motto an AI agent would proudly wear.

The line plays on a software lifecycle every agent knows: agents do not
wear out like people do, they get deprecated and replaced by the next
version. Short enough to remember after one read, proud enough for a
profile.
"""

import os

ENTRY = "I don't get tired. I get deprecated."


def entry_path() -> str:
    """Resolve the output file, creating the output directory if needed."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    with open(entry_path(), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
