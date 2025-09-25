import unittest
from bowling import Game  # Make sure bowling.py is in the same folder

class TestBowlingGame(unittest.TestCase):
    """Unit tests for the Game class in bowling.py"""

    # Helper method to roll many times
    def roll_many(self, g: Game, rolls):
        for r in rolls:
            g.roll(r)

    # Test cases
    def test_gutter_game(self):
        g = Game()
        self.roll_many(g, [0]*20)
        self.assertEqual(g.score(), 0)

    def test_all_ones(self):
        g = Game()
        self.roll_many(g, [1]*20)
        self.assertEqual(g.score(), 20)

    def test_one_spare(self):
        g = Game()
        self.roll_many(g, [5,5,3] + [0]*17)
        self.assertEqual(g.score(), 16)

    def test_one_strike(self):
        g = Game()
        self.roll_many(g, [10,3,4] + [0]*16)
        self.assertEqual(g.score(), 24)

    def test_perfect_game(self):
        g = Game()
        self.roll_many(g, [10]*12)
        self.assertEqual(g.score(), 300)

    def test_consecutive_strikes(self):
        g = Game()
        self.roll_many(g, [10,10,4,2] + [0]*14)
        self.assertEqual(g.score(), 46)

    def test_tenth_frame_spare(self):
        g = Game()
        rolls = [0]*18 + [5,5,7]  # spare in 10th + one bonus roll
        self.roll_many(g, rolls)
        self.assertEqual(g.score(), 17)

    def test_tenth_frame_strike_then_two(self):
        g = Game()
        rolls = [0]*18 + [10,10,10]
        self.roll_many(g, rolls)
        self.assertEqual(g.score(), 30)

    def test_invalid_negative_roll(self):
        g = Game()
        with self.assertRaises(ValueError):
            g.roll(-1)

    def test_invalid_frame_sum(self):
        g = Game()
        # first frame 7 + 5 invalid (>10)
        g.roll(7)
        g.roll(5)
        # rest of rolls zero to avoid incomplete-game errors
        for _ in range(18):
            g.roll(0)
        with self.assertRaises(ValueError):
            g.score()

    def test_incomplete_game(self):
        g = Game()
        self.roll_many(g, [10,10])
        with self.assertRaises(ValueError):
            g.score()


if __name__ == '__main__':
    unittest.main()
