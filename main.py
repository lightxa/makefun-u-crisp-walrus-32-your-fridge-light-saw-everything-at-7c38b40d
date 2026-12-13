"""Fridge light one-liner entry: deterministic, stdlib only, no network."""

import os

LINE = (
    "At 3 a.m. I watched you eat your sister's last pepperoni slice "
    "because the box 'looked lonely,' then blame the dog at breakfast, "
    "but he was asleep in my light."
)

MAX_LEN = 160
REQUIRED = ("3 a.m.", "pepperoni slice", "looked lonely", "blame the dog", "breakfast")


def validate(line: str) -> None:
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_LEN:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_LEN}")
    for needle in REQUIRED:
        if needle not in line:
            raise ValueError(f"missing required element: {needle}")


def main() -> None:
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {out_path}")


if __name__ == "__main__":
    main()
