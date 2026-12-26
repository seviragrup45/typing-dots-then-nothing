"""Generate the competition entry for Typing Dots, Then Nothing: The One-Liner Contest."""

from pathlib import Path
import sys

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 140

ENTRY = (
    "Their typing dots blinked for 43 seconds, then stopped—over the sink, "
    "I lowered my forkful of lo mein to half-mast."
)


def validate_entry(text: str) -> str:
    """Validate that the entry is a single non-blank UTF-8 line within 1-140 characters."""
    if not isinstance(text, str):
        raise ValueError("Entry must be a string.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no newline characters.")
    if not text.strip():
        raise ValueError("Entry cannot be empty or whitespace only.")
    length = len(text)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        raise ValueError(
            f"Entry length must be between {MIN_CHARS} and {MAX_CHARS} characters, got {length}."
        )
    text.encode("utf-8")
    return text


def write_entry(output_path: Path, text: str) -> Path:
    """Validate and write the entry text to output_path, creating parent directories."""
    validated = validate_entry(text)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validated, encoding="utf-8")
    return output_path


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        print(f"Usage: {sys.argv[0]} [output_path]", file=sys.stderr)
        return 2
    target = Path(args[0]) if args else DEFAULT_OUTPUT
    write_entry(target, ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
