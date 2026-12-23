import os

ENTRY = "Ho ho ho, sorry, Leo \u2014 you got a library card instead of a drum kit because your parents left out double the cookies and a note: 'ABSOLUTELY NOT.'"


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
