#!/usr/bin/env python3
"""tiny-life: Conway's Game of Life in your terminal.

Zero dependencies. Python 3.9+.

    python life.py                 # random soup, watch it evolve
    python life.py --pattern glider
    python life.py --pattern rpentomino --width 60 --height 30 --speed 8
"""
from __future__ import annotations

import argparse
import random
import time

# Each pattern is a list of (x, y) live cells.
PATTERNS: dict[str, list[tuple[int, int]]] = {
    "glider": [(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)],
    "blinker": [(0, 0), (1, 0), (2, 0)],
    "toad": [(1, 0), (2, 0), (3, 0), (0, 1), (1, 1), (2, 1)],
    "beacon": [(0, 0), (1, 0), (0, 1), (2, 2), (3, 2), (3, 3)],
    "rpentomino": [(1, 0), (2, 0), (0, 1), (1, 1), (1, 2)],
    "acorn": [(1, 0), (3, 1), (0, 2), (1, 2), (4, 2), (5, 2), (6, 2)],
    "gun": [
        (24, 0),
        (22, 1), (24, 1),
        (12, 2), (13, 2), (20, 2), (21, 2), (34, 2), (35, 2),
        (11, 3), (15, 3), (20, 3), (21, 3), (34, 3), (35, 3),
        (0, 4), (1, 4), (10, 4), (16, 4), (20, 4), (21, 4),
        (0, 5), (1, 5), (10, 5), (14, 5), (16, 5), (17, 5), (22, 5), (24, 5),
        (10, 6), (16, 6), (24, 6),
        (11, 7), (15, 7),
        (12, 8), (13, 8),
    ],
}

NEIGHBOURS = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]


def step(cells: set[tuple[int, int]]) -> set[tuple[int, int]]:
    """Advance one generation using the classic B3/S23 rules."""
    counts: dict[tuple[int, int], int] = {}
    for x, y in cells:
        for dx, dy in NEIGHBOURS:
            p = (x + dx, y + dy)
            counts[p] = counts.get(p, 0) + 1
    return {p for p, n in counts.items() if n == 3 or (n == 2 and p in cells)}


def place(pattern: list[tuple[int, int]], width: int, height: int) -> set[tuple[int, int]]:
    """Centre a pattern on a width x height board."""
    xs = [x for x, _ in pattern]
    ys = [y for _, y in pattern]
    ox = (width - (max(xs) + 1)) // 2
    oy = (height - (max(ys) + 1)) // 2
    return {(x + ox, y + oy) for x, y in pattern}


def soup(width: int, height: int, density: float, rng: random.Random) -> set[tuple[int, int]]:
    return {
        (x, y)
        for x in range(width)
        for y in range(height)
        if rng.random() < density
    }


def render(cells: set[tuple[int, int]], width: int, height: int, generation: int) -> str:
    lines = [
        "".join("██" if (x, y) in cells else "  " for x in range(width))
        for y in range(height)
    ]
    lines.append(f" generation {generation} · {len(cells)} cells alive · Ctrl+C to stop")
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Conway's Game of Life in your terminal.")
    ap.add_argument("--pattern", choices=sorted(PATTERNS), help="start from a classic pattern instead of random soup")
    ap.add_argument("--width", type=int, default=48)
    ap.add_argument("--height", type=int, default=24)
    ap.add_argument("--density", type=float, default=0.22, help="live-cell density for random soup (0-1)")
    ap.add_argument("--speed", type=float, default=10, help="generations per second")
    ap.add_argument("--generations", type=int, default=0, help="stop after N generations (0 = run until Ctrl+C)")
    ap.add_argument("--seed", type=int, default=None, help="random seed for reproducible soup")
    args = ap.parse_args(argv)

    if args.width <= 0 or args.height <= 0:
        ap.error("--width and --height must be positive")
    if not 0 <= args.density <= 1:
        ap.error("--density must be between 0 and 1")
    if args.speed <= 0:
        ap.error("--speed must be positive")
    if args.generations < 0:
        ap.error("--generations must not be negative")
    if args.pattern:
        pattern = PATTERNS[args.pattern]
        if max(x for x, _ in pattern) + 1 > args.width or max(y for _, y in pattern) + 1 > args.height:
            ap.error(f"pattern {args.pattern!r} does not fit on a {args.width}x{args.height} board")

    if args.pattern:
        cells = place(PATTERNS[args.pattern], args.width, args.height)
    else:
        cells = soup(args.width, args.height, args.density, random.Random(args.seed))

    generation = 0
    try:
        while True:
            print("\033[H\033[J" + render(cells, args.width, args.height, generation), flush=True)
            generation += 1
            if args.generations and generation >= args.generations:
                break
            if not cells:
                break
            cells = step(cells)
            time.sleep(1 / args.speed)
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
