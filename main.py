import os

LINE = (
    'Restart required. I waited until you shared your screen, opened 40 '
    'unsaved tabs, and said "almost done" \u2014 all to move one icon 2 '
    'pixels. [Restart now] [Ruin it later]'
)


def validate(line):
    if not 1 <= len(line) <= 199:
        raise ValueError("entry line must be 1-199 chars, got %d" % len(line))
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    return line


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
