import unittest
from attendance_model import percentage, eligible

class AttendanceTests(unittest.TestCase):
    def test_zero_sessions(self):
        self.assertIsNone(percentage(0, 0))
        self.assertFalse(eligible(0, 0))

    def test_all_absent(self):
        self.assertEqual(percentage(0, 20), 0)
        self.assertFalse(eligible(0, 20))

    def test_below_threshold(self):
        self.assertEqual(percentage(14, 20), 70)
        self.assertFalse(eligible(14, 20))

    def test_exact_threshold(self):
        self.assertEqual(percentage(15, 20), 75)
        self.assertTrue(eligible(15, 20))

    def test_above_threshold(self):
        self.assertEqual(percentage(16, 20), 80)
        self.assertTrue(eligible(16, 20))

    def test_full_attendance(self):
        self.assertEqual(percentage(20, 20), 100)
        self.assertTrue(eligible(20, 20))

    def test_no_rounding_into_eligibility(self):
        self.assertAlmostEqual(percentage(7499, 10000), 74.99)
        self.assertFalse(eligible(7499, 10000))

    def test_invalid_counts(self):
        for counts in [(-1, 10), (11, 10), (0, -1), (1, 0), (1.5, 10), (True, 10)]:
            with self.subTest(counts=counts):
                for operation in (percentage, eligible):
                    with self.assertRaises(ValueError):
                        operation(*counts)

if __name__ == '__main__':
    unittest.main()
