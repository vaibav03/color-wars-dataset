"""Rebuild the board of a Color Wars game at any turn.

Usage:  python tools/decode.py data/boards_final/r01-s01.json 500
Prints the board at turn 500 (34 rows of 36 chars).
In code:  from decode import boards;  for turn, board in boards(path): ...
"""
import json
import sys

COLS, ROWS = 36, 34


def boards(path):
    """Yield (turn, board) for turn 0 .. last_turn. A board is a 1224-char string, row by row."""
    g = json.load(open(path))
    bd = list(g['start'])
    yield 0, ''.join(bd)
    chunks = g['changes'].split(',') if g['last_turn'] else []
    for t, c in enumerate(chunks, start=1):
        for k in range(0, len(c), 3):
            bd[int(c[k], 36) * 36 + int(c[k + 1], 36)] = c[k + 2]
        yield t, ''.join(bd)


if __name__ == '__main__':
    want = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    for turn, b in boards(sys.argv[1]):
        if turn == want:
            print('\n'.join(b[r * COLS:(r + 1) * COLS] for r in range(ROWS)))
            break
