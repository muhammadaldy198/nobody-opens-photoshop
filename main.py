from pathlib import Path

# One line, spoken by the laptop itself, written exactly as judged.

LINE = "Sorry, I'm dying at 1% and taking the screen hostage: silence, dim lights, and nobody opens Photoshop."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
