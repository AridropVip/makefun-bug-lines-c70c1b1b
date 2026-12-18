"""A bug-report subject line where the reporter is clearly at fault."""

import os

SUBJECT = (
    "BUG: App deleted the production database right after I clicked "
    "the big red button labeled 'Delete production database (seriously, don't)'"
)

LIMIT = 200


def build_entry():
    line = SUBJECT
    assert "\n" not in line
    assert 1 <= len(line) <= LIMIT
    assert line.startswith("BUG:")
    assert "I clicked" in line
    return line


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


def main():
    line = build_entry()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
