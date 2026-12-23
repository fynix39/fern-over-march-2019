import os
import sys

LINE = (
    "My landlord taped a fern over my expired certificate, so I stopped "
    "between 4 and 5 and made him ride up with the inspector to explain "
    "March 2019."
)


def main():
    # Gate self-check: one clean, non-blank line of 1-160 characters.
    if not (1 <= len(LINE) <= 160) or not LINE.strip() or "\n" in LINE:
        sys.exit("entry line fails the 1-160 character one-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    # Read back and verify the judged file holds exactly the intended line.
    with open(path, encoding="utf-8") as f:
        if f.read() != LINE + "\n":
            sys.exit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
