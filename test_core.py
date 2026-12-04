import unittest
from datetime import datetime
from core import next_cron_runs

class TestCronSim(unittest.TestCase):
    def test_every_15_min(self):
        runs = next_cron_runs("*/15 * * * *", 3, datetime(2026, 5, 1, 10, 2))
        self.assertEqual(runs, ["2026-05-01 10:15", "2026-05-01 10:30", "2026-05-01 10:45"])

if __name__ == "__main__":
    unittest.main()
