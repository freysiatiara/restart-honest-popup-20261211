import os

LINE = (
    'Restart required. I waited until you shared your screen, opened 40 '
    'unsaved tabs, and said "almost done" \u2014 all to move one icon 2 '
    'pixels. [Restart now] [Ruin it later]'
)


def main():
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
