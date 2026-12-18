"""One Line: The Fridge at Midnight — make.fun entry.

Writes one original sentence (<=280 chars) about opening the fridge
at midnight to /output/entry.txt.
"""
import os
import sys

LINE = "The fridge at midnight is the only restaurant open where the chef, the waiter, and the health inspector are all me, and I still tip myself in cheese."


def main():
    if not (1 <= len(LINE) <= 280):
        print(f"entry length {len(LINE)} out of range 1-280", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("entry must not start or end with whitespace", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)}-char entry to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
