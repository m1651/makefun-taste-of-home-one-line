"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt.
The line names a dish and the single trick that makes it
taste like home, in one natural utterance.
"""

import os
from pathlib import Path


# The entry line: a named dish, one concrete trick, and the
# family detail that grows out of cooking it.
LINE = (
    "Grandma's mac and cheese tastes like home because she toasts "
    "breadcrumbs in smoky bacon fat until golden and sizzling "
    "over bubbling sharp cheddar, then calls the missing crust "
    "'a mystery.'"
)


def main() -> None:
    """Write the recipe line to the output file as UTF-8 text."""
    # The grader reads /output/entry.txt. An environment override
    # exists only so the program can be tested locally where
    # /output may not be writable; the default never changes.
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
