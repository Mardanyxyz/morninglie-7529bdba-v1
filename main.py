"""Write the one-sentence morning lie for the make.fun bounty."""

import os

LINE = (
    "Every morning I tell myself tomorrow I'll eat breakfast at the "
    "table, then I eat two biscuits over the sink so there are no "
    "crumbs to explain."
)


def main() -> None:
    """Write the entry line where the harness expects it."""
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        output_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
