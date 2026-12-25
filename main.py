import os
import sys
from pathlib import Path

TEXT = "Simmer chicken stock with garlic 10 minutes, cook noodles 2 minutes, add miso tare, top with egg, spinach and scallions, and swirl in tahini until the broth wears thin pale clouds."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
