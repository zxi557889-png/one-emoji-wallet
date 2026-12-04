#!/usr/bin/env python3
"""One Emoji for Your Wallet Today entry.

Writes exactly one emoji to /output/entry.txt — nothing else.
Gate: 1-280 characters of UTF-8 text, not only white space.
The wallet mood: melting. 🫠 — the portfolio is melting, the face is
melting, and every trader knows the feeling instantly. No words, no
letters, no numbers: one emoji, one mood.
"""

LINE = "🫠"


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 280, f"line must be 1-280 characters, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    # Exactly one emoji: no letters, digits or spaces may sneak in.
    assert not any(c.isalnum() or c.isspace() for c in line), "entry must be exactly one emoji"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
