from pathlib import Path

ENTRY = "Sorry — Zoom picked 8:59 to update and handed me back at 9:08, freshly humbled."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
