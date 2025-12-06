import unittest
from datetime import datetime, timedelta

from app.strategy import moving_average, moving_average_crossover


class TestStrategy(unittest.TestCase):
    def test_moving_average_basic(self):
        values = [1, 2, 3, 4, 5]
        ma = moving_average(values, window=3)
        self.assertIsNone(ma[0])
        self.assertIsNone(ma[1])
        self.assertAlmostEqual(ma[2], 2.0)
        self.assertAlmostEqual(ma[3], 3.0)
        self.assertAlmostEqual(ma[4], 4.0)

    def test_moving_average_invalid_window(self):
        with self.assertRaises(ValueError):
            moving_average([1, 2, 3], window=0)

    def test_crossover_signals_exist(self):
        dates = [datetime(2024, 1, 1) + timedelta(days=i) for i in range(10)]
        closes = [1, 1.1, 1.2, 1.3, 1.4, 1.45, 1.5, 1.48, 1.47, 1.5]

        result = moving_average_crossover(
            dates=dates,
            closes=closes,
            short_window=2,
            long_window=3,
        )

        self.assertIn("total_return_pct", result)
        self.assertIsInstance(result["signals"], list)

    def test_crossover_invalid_windows(self):
        dates = [datetime(2024, 1, 1)]
        closes = [1.0]
        with self.assertRaises(ValueError):
            moving_average_crossover(dates, closes, short_window=5, long_window=3)


if __name__ == "__main__":
    unittest.main()
