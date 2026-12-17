"""Job explained to grandma: data analysis as reading a diary."""

import os
from pathlib import Path

ENTRY = (
    "Grandma, as a data analyst I read a company's diary of numbers "
    "and tell it which habits cost it money."
)
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> str:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    return ENTRY


if __name__ == "__main__":
    print(write_entry())
