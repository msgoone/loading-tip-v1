"""Write one loading screen tip for real life to /output/entry.txt."""

import os

TIP = (
    "Tip: one trip with 6 grocery bags saves 2 minutes and both arms; "
    "wisdom was never in your build."
)


def main() -> None:
    # Gate: 1-160 chars, single sentence of at most 25 words.
    assert 1 <= len(TIP) <= 160, len(TIP)
    assert len(TIP.split()) <= 25, len(TIP.split())
    assert TIP.count(".") == 1 and TIP.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TIP + "\n")


if __name__ == "__main__":
    main()
