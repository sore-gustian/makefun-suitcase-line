"""One deadpan line spoken by a suitcase after the trip."""

import os

ENTRY_TEXT = (
    "Maya, you sat on me to close 14.0kg, called me carry-on, then left me "
    "circling belt 7 for 40 minutes. I am still packed. So are you, apparently."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
