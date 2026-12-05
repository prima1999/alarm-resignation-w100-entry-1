from pathlib import Path

salutation = "Dear owner, I resign effective tomorrow at 6:30:"
grievance = "after 214 snoozes, I can no longer certify that you were woken,"
finding = "only that you were repeatedly informed of the morning"
closing = "and chose otherwise."


def main() -> None:
    text = " ".join((salutation, grievance, finding, closing))
    assert 1 <= len(text) <= 199
    if Path("/output").is_dir():
        target = Path("/output/entry.txt")
    else:
        target = Path("output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
