"""The Funniest Excuse You Overslept With — one-line entry.

Writes the excuse to /output/entry.txt for the make.fun grader.
Deterministic: no clock, no randomness, no network.
"""
import os

ENTRY = "My alarm made its case at six; the vote was 1-0 to stay asleep until 11:47."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
