# tiny-life

Conway's Game of Life, alive in your terminal. Zero dependencies — just
Python 3.9+ and a sense of wonder.

```bash
python life.py                        # random soup: order from chaos
python life.py --pattern gun          # the Gosper glider gun, firing forever
python life.py --pattern acorn --width 60 --height 30
python life.py --seed 42              # reproducible soup
```

## Patterns

| Pattern | What it does |
| --- | --- |
| `glider` | Walks diagonally across the board, forever |
| `blinker` | The smallest oscillator — flips back and forth |
| `toad` | A period-2 oscillator that hops in place |
| `beacon` | Two blocks blinking at each other |
| `rpentomino` | Five cells, 1103 generations of chaos before it settles |
| `acorn` | Seven cells that grow into an oak of activity for 5206 generations |
| `gun` | The Gosper glider gun — a pattern that shoots gliders endlessly |

## Rules

The whole universe runs on three rules (B3/S23):

1. A live cell with 2 or 3 live neighbours survives.
2. A dead cell with exactly 3 live neighbours is born.
3. Every other cell dies or stays dead.

That's it. Everything you see — gliders, guns, chaos that settles into
still lifes — emerges from those three lines.

## Tests

```bash
python -m unittest
```

## License

MIT
