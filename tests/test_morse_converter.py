"""
Unit tests for the morse_converter module.

Run from the project folder:

python -m unittest discover -s tests -p "test_*.py"
"""

import unittest

from morse_converter import text_to_morse, morse_to_text, normalize_text


class TestMorseConverter(unittest.TestCase):
    """
    Test cases for text and Morse conversion functions.
    """

    def test_text_to_morse_single_word(self):
        self.assertEqual(
            text_to_morse("HELLO"),
            ".... . .-.. .-.. ---"
        )

    def test_text_to_morse_multiple_words(self):
        self.assertEqual(
            text_to_morse("HELLO WORLD"),
            ".... . .-.. .-.. --- / .-- --- .-. .-.. -.."
        )

    def test_morse_to_text_single_word(self):
        self.assertEqual(
            morse_to_text(".... . .-.. .-.. ---"),
            "HELLO"
        )

    def test_morse_to_text_multiple_words(self):
        self.assertEqual(
            morse_to_text(".... . .-.. .-.. --- / .-- --- .-. .-.. -.."),
            "HELLO WORLD"
        )

    def test_numbers(self):
        self.assertEqual(
            text_to_morse("123"),
            ".---- ..--- ...--"
        )

    def test_punctuation(self):
        self.assertEqual(
            text_to_morse("HI!"),
            ".... .. -.-.--"
        )

    def test_unknown_character(self):
        self.assertEqual(
            text_to_morse("HELLO 😊"),
            ".... . .-.. .-.. --- / [?]"
        )

    def test_invalid_morse(self):
        self.assertEqual(
            morse_to_text(".... invalid"),
            "H?"
        )

    def test_normalize_accents(self):
        self.assertEqual(
            normalize_text("Olá"),
            "OLA"
        )

    def test_preserve_international_symbol(self):
        self.assertEqual(
            text_to_morse("Ñ", preserve_international=True),
            "--.--"
        )


if __name__ == "__main__":
    unittest.main()