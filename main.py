"""Date Alone — entry for the make.fun bounty Just One More Dependency.

One line, no imports beyond the standard library. Fittingly, this
entry needs exactly zero dependencies to defend needing one more.
"""

import os

ENTRY = (
    "This 8-byte helper is essential — without it, my 1.2 GB "
    "node_modules would have to admit it can format a date alone."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
