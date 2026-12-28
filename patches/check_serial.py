"""Looks for the default serial number in the built app.

Swift keeps text of up to 15 letters inside the instructions, not in the text section,
so grep cannot find "C02000000000". Its first four letters are put into a register in two steps.
"""
import array
import sys

MOVES = (0xD2800000, 0xF2800000)  # movz and movk, 64 bit


def move(word, letters, half):
    value = int.from_bytes(letters, "little")
    return any(word & 0xFFFFFFE0 == base | half << 21 | value << 5 for base in MOVES)


def has_serial(data):
    if b"C02000000000" in data:
        return True
    words = array.array("I", data[: len(data) // 4 * 4])
    for i, word in enumerate(words):
        if word & 0xFF800000 in MOVES and move(word, b"C0", 0):
            if any(move(w, b"20", 1) and (w ^ word) & 31 == 0 for w in words[i + 1 : i + 6]):
                return True
    return False


if __name__ == "__main__":
    with open(sys.argv[1], "rb") as file:
        sys.exit(0 if has_serial(file.read()) else "::error::The default serial number is missing")
