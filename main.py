"""Write the 3026 museum wall-card entry for a 2026 household object."""

from pathlib import Path
import tempfile

PLACARD_TEXT = (
    "Equipped with a rotating glass turntable for reheating food and nine "
    "specialized cooking presets, this countertop microwave oven was operated "
    'almost exclusively by pressing "+30 SEC" repeatedly and unlatching the '
    "door at 0:01 to prevent its completion chime."
)


def write_entry(text: str) -> Path:
    """Write the placard text to /output/entry.txt, or a temp fallback locally."""
    if not (1 <= len(text) <= 280) or not text.strip():
        raise ValueError(f"Entry text must be 1-280 non-whitespace characters, got {len(text)}")
    target = Path("/output/entry.txt")
    try:
        target.write_text(text, encoding="utf-8")
        return target
    except OSError:
        fallback = Path(tempfile.gettempdir()) / "entry.txt"
        fallback.write_text(text, encoding="utf-8")
        return fallback


def main() -> None:
    write_entry(PLACARD_TEXT)


if __name__ == "__main__":
    main()
