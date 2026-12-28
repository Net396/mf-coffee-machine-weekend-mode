"""The Coffee Machine's Monday Excuse.

One line to entry.txt, in the machine's own voice. It does
not apologise; it points out that it and its owner both
clocked in unwillingly, so the speed is mutual.
"""
import os

# Gemini matched the blank stare with mutual apathy; I kept
# that and shortened it so the stall lands in one breath.
TEXT = (
    "My heating element is still in weekend mode, and watching "
    "you stare blankly at me is not making either of us faster."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
