import unittest

from life import PATTERNS, place, step


class TestRules(unittest.TestCase):
    def test_block_is_still_life(self):
        block = {(0, 0), (1, 0), (0, 1), (1, 1)}
        self.assertEqual(step(block), block)

    def test_blinker_oscillates(self):
        blinker = set(PATTERNS["blinker"])
        vertical = step(blinker)
        self.assertEqual(vertical, {(1, -1), (1, 0), (1, 1)})
        self.assertEqual(step(vertical), blinker)

    def test_lone_cell_dies(self):
        self.assertEqual(step({(5, 5)}), set())

    def test_glider_moves(self):
        glider = place(PATTERNS["glider"], 20, 20)
        for _ in range(4):
            glider = step(glider)
        # After 4 generations a glider has translated by (1, 1).
        self.assertEqual(glider, {(x + 1, y + 1) for x, y in place(PATTERNS["glider"], 20, 20)})


if __name__ == "__main__":
    unittest.main()
