import unittest

from src.tools.flights import flight_search


class TestFlightSearch(unittest.TestCase):

    def test_known_destination(self):
        result = flight_search("Seattle")

        self.assertEqual(
            result["airlines"],
            [
                "AnyCompany05 Airlines",
                "AnyCompany02 Airlines"
            ]
        )

    def test_case_insensitive(self):
        result = flight_search("  SEATTLE  ")

        self.assertEqual(len(result["airlines"]), 2)

    def test_unknown_destination(self):
        result = flight_search("Madrid")

        self.assertEqual(result["airlines"], [])


if __name__ == "__main__":
    unittest.main()