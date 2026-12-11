"""Entry program for a make.fun letter bounty.

Writes one short, warm letter to a friend after their first crypto
mistake. The grader reads /output/entry.txt; an optional first argument
overrides that path for local testing. Standard library only, no
network access, and the output is fully deterministic.
"""

import os
import sys

DEFAULT_OUTPUT = "/output/entry.txt"

LETTER = (
    "Hey — I'm sorry. That hot, hollow embarrassment after a first crypto "
    "mistake, standing there in wet socks while everyone else looks dry, is "
    "awful and completely normal. One honest lesson: if you can't explain "
    "why you bought it, in plain words, over one quiet coffee, you didn't "
    "buy an investment, you bought a feeling. You're not foolish; you "
    "noticed, you told me, and that is already the repair starting. Eat "
    "something real, leave the chart alone tonight, and let boring be your "
    "strategy for a while. You didn't lose wisdom; you bought a very loud "
    "teacher."
)


def resolve_output_path(argv: list[str]) -> str:
    """Return the CLI-provided output path, or the grader default."""
    return argv[1] if len(argv) > 1 else DEFAULT_OUTPUT


def main() -> None:
    output_path = resolve_output_path(sys.argv)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LETTER + "\n")


if __name__ == "__main__":
    main()
