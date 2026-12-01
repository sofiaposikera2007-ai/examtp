import unittest
from vacation import vacation_days, InvalidDataError

class TestVacation(unittest.TestCase):
    def test_zero(self):        self.assertEqual(vacation_days(0), 0)
    def test_full_year(self):   self.assertEqual(vacation_days(365), 24)
    def test_half_year(self):   self.assertEqual(vacation_days(183), 12)
    def test_negative(self):
        with self.assertRaises(InvalidDataError): vacation_days(-1)
    def test_too_big(self):
        with self.assertRaises(InvalidDataError): vacation_days(366)
    def test_string(self):
        with self.assertRaises(InvalidDataError): vacation_days("10")

if __name__ == "__main__":
    unittest.main()