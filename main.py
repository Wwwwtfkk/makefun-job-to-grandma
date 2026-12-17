"""Explain Your Job to Grandma: one line to /output/entry.txt."""
import os

# Data analyst, in grandma's language: a diary of numbers.
LINE = (
    "Grandma, as a data analyst I read a company's diary of numbers "
    "and tell it which habits cost it money."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
