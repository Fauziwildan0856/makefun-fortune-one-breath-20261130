import os
import sys

ENTRY = "The feed will wait; your attention is the one thing it cannot refresh."
EXPECTED_LENGTH = 70


def main():
    entry = ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != entry:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if len(back) != EXPECTED_LENGTH:
        print("expected %d characters, got %d" % (EXPECTED_LENGTH, len(back)), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
