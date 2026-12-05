import os


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    text = "Dragonsneeze"
    assert 1 <= len(text) <= 16 and not any(char.isspace() for char in text) and text.isalpha()

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
        entry_file.write(text)


if __name__ == "__main__":
    main()
