import os

TEXT = "Fourth opening at 2 AM — even the baking soda is pretending to be asleep."


def write_entry():
    """Write the one-line entry exactly, creating the output dir if needed."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
