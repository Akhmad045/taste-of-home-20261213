"""Taste of Home: One Line, One Trick — write the recipe line to /output/entry.txt."""

import os

LINE = (
    "Mum's beef rendang: simmer coconut milk till it splits and fries the "
    "spoon-tender beef mahogany in its own glossy oil; Dad guards the pot, yet a "
    'bowl still vanishes to "just tasting".'
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, single line, not only whitespace.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE

    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)

    with open("/output/entry.txt", "rb") as fh:
        written = fh.read()
    assert written == data, (written, data)
    print(f"wrote {len(data)} bytes, {len(LINE)} chars")


if __name__ == "__main__":
    main()
