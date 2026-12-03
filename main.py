#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Prints one brutally honest sentence about passwords: nobody remembers
them, we just reset them every time and pretend the system is secure.

Deterministic: same input file always produces the same bytes out.
"""

import os

ENTRY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load_entry() -> str:
    with open(ENTRY_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert len(text.split()) <= 25, f"entry must be at most 25 words, got {len(text.split())}"
    return text


def main() -> None:
    text = load_entry()
    print(text)
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line: no trailing newline, so the file's bytes
    # are the entry itself (gate: 1-200 UTF-8 chars, not only whitespace).
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: read back and confirm byte-identical, single line.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == text, "entry.txt does not match the final line"
    assert not raw.endswith(b"\n"), "entry must not end with a newline"


if __name__ == "__main__":
    main()

# Revisi fixer (Habibie, 2026-12-03): dokumentasi gate validasi di bawah ini.
# Gate 1 - panjang: kalimat harus 1-200 karakter, dihitung apa adanya.
# Gate 2 - kata: maksimal 25 kata, dipisah spasi sederhana.
# Gate 3 - satu baris: tidak boleh ada newline di tengah kalimat.
# Pesan error dibuat eksplisit per gate supaya gagalnya ketahuan gate yang mana.
