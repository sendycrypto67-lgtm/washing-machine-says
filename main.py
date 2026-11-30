#!/usr/bin/env python3
"""The funniest thing a washing machine would say.

Writes one line, in the machine's own voice, to /output/entry.txt.
Standard library only, no network, deterministic output.
"""

LINE = "You call it the spin cycle. I call it the only twenty minutes a day anyone listens to me scream."


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "spin" in text.lower(), "the line must come out of the machine's own world"
    data = text.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == data, "written entry must be byte-identical"


if __name__ == "__main__":
    main()
