import unittest

from roman import MAX, MIN, convert, from_roman, to_roman


class ToRoman(unittest.TestCase):
    def test_known_values(self):
        cases = {1: "I", 4: "IV", 9: "IX", 14: "XIV", 40: "XL", 90: "XC", 400: "CD",
                 1994: "MCMXCIV", 2026: "MMXXVI", 3888: "MMMDCCCLXXXVIII", 3999: "MMMCMXCIX"}
        for number, numeral in cases.items():
            self.assertEqual(to_roman(number), numeral)

    def test_out_of_range(self):
        for number in (0, -1, 4000):
            with self.assertRaises(ValueError):
                to_roman(number)

    def test_rejects_non_integers(self):
        for value in (3.0, "3", None, True):
            with self.assertRaises(TypeError):
                to_roman(value)


class FromRoman(unittest.TestCase):
    def test_every_number_round_trips(self):
        for number in range(MIN, MAX + 1):
            self.assertEqual(from_roman(to_roman(number)), number)

    def test_case_and_whitespace(self):
        self.assertEqual(from_roman("  mcmxciv "), 1994)

    def test_rejects_malformed_numerals(self):
        # Each of these adds up to something if you just sum the symbols.
        for bad in ("IIII", "VV", "IC", "IL", "XM", "VX", "IIV", "IXI", "MMMM", "CMCM", "XCX"):
            with self.subTest(bad), self.assertRaises(ValueError):
                from_roman(bad)

    def test_rejects_junk(self):
        for bad in ("", "   ", "ABC", "X1", "12"):
            with self.subTest(bad), self.assertRaises(ValueError):
                from_roman(bad)


class Convert(unittest.TestCase):
    def test_picks_direction_from_input(self):
        self.assertEqual(convert("1994"), "MCMXCIV")
        self.assertEqual(convert("MCMXCIV"), "1994")


if __name__ == "__main__":
    unittest.main()
