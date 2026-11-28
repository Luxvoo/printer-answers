import os
import sys

LINE = "You only talk to me when something is wrong. Fine. It was the paper tray. It is always the paper tray."


def main() -> None:
    assert 1 <= len(LINE) <= 240 and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
