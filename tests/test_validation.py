import unittest
from pydantic import ValidationError
from app.schemas import OHLCVIn


class TestOHLCVValidation(unittest.TestCase):
    def test_valid_input(self):
        payload = {
            "datetime": "2014-01-24T00:00:00",
            "open": 113.15,
            "high": 115.35,
            "low": 113.0,
            "close": 114.0,
            "volume": 5737135
        }
        obj = OHLCVIn(**payload)
        self.assertEqual(obj.volume, 5737135)

    def test_invalid_volume_type(self):
        payload = {
            "datetime": "2014-01-24T00:00:00",
            "open": 113.15,
            "high": 115.35,
            "low": 113.0,
            "close": 114.0,
            "volume": "not-an-int"
        }
        with self.assertRaises(ValidationError):
            OHLCVIn(**payload)

    def test_missing_required_field(self):
        payload = {
            "datetime": "2014-01-24T00:00:00",
            "open": 113.15,
            "high": 115.35,
            "low": 113.0,
            # "close" missing
            "volume": 5737135
        }
        with self.assertRaises(ValidationError):
            OHLCVIn(**payload)


if __name__ == "__main__":
    unittest.main()
