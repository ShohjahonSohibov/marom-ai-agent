import unittest
from datetime import datetime, timezone
from marom import Commitment, Status

class MaromTests(unittest.TestCase):
    def test_commitment_lifecycle(self):
        c = Commitment("Write report")
        c.schedule(datetime.now(timezone.utc)); c.complete()
        self.assertEqual(c.status, Status.COMPLETED)
    def test_invalid_completion_is_rejected(self):
        with self.assertRaises(ValueError): Commitment("Task").complete()

if __name__ == "__main__": unittest.main()
