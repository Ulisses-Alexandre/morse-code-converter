"""
Morse converter module.

This module contains the core conversion logic:
- text to Morse code
- Morse code to text
- accented character normalization
- support for international characters
"""

import unicodedata


MORSE_CODE = {
    # Letters
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
    "Z": "--..",

    # Numbers
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",

    # Standard punctuation and symbols
    ".": ".-.-.-",
    ",": "--..--",
    "?": "..--..",
    "'": ".----.",
    "!": "-.-.--",
    "/": "-..-.",
    "(": "-.--.",
    ")": "-.--.-",
    "&": ".-...",
    ":": "---...",
    ";": "-.-.-.",
    "=": "-...-",
    "+": ".-.-.",
    "-": "-....-",
    "_": "..--.-",
    '"': ".-..-.",
    "$": "...-..-",
    "@": ".--.-.",

    # International / extended characters
    "À": ".--.-",
    "Å": ".--.-",
    "Ä": ".-.-",
    "Ą": ".-.-",
    "Æ": ".-.-",
    "Ć": "-.-..",
    "Ĉ": "-.-..",
    "Ç": "-.-..",
    "Ð": "..--.",
    "É": "..-..",
    "È": ".-..-",
    "Ę": "..-..",
    "Ĝ": "--.-.",
    "Ĥ": "----",
    "Ĵ": ".---.",
    "Ł": ".-..-",
    "Ń": "--.--",
    "Ñ": "--.--",
    "Ó": "---.",
    "Ö": "---.",
    "Ø": "---.",
    "Ś": "...-...",
    "Ŝ": "...-.",
    "Š": "----",
    "Þ": ".--..",
    "Ü": "..--",
    "Ŭ": "..--",
    "Ź": "--..-.",
    "Ż": "--..-",
    "Ž": "--..-",

    # Spanish punctuation
    "¿": "..-.-",
    "¡": "--...-",
}


TEXT_CODE = {value: key for key, value in MORSE_CODE.items()}


def normalize_text(text, preserve_international=False):
    """
    Normalize text before conversion.

    If preserve_international is False:
        Accented characters are converted to their closest ASCII equivalent.
        Example: 'Olá' becomes 'OLA'

    If preserve_international is True:
        International characters supported by MORSE_CODE are preserved.
        Example: 'Ñ' remains 'Ñ'
    """
    text = text.upper()

    if preserve_international:
        return text

    normalized = unicodedata.normalize("NFD", text)
    without_accents = ""

    for char in normalized:
        if unicodedata.category(char) != "Mn":
            without_accents += char

    return without_accents


def text_to_morse(text, preserve_international=False):
    """
    Convert plain text into Morse code.

    Spaces between words are represented by '/'.
    Unknown characters are represented by '[?]'.
    """
    normalized_text = normalize_text(
        text,
        preserve_international=preserve_international
    )

    morse_message = []

    for char in normalized_text:
        if char == " ":
            morse_message.append("/")
        elif char in MORSE_CODE:
            morse_message.append(MORSE_CODE[char])
        else:
            morse_message.append("[?]")

    return " ".join(morse_message)


def morse_to_text(morse):
    """
    Convert Morse code into plain text.

    Letters must be separated by spaces.
    Words must be separated by '/'.

    Invalid Morse symbols are represented by '?'.
    """
    words = morse.strip().split(" / ")
    decoded_message = []

    for word in words:
        letters = word.split()
        decoded_word = ""

        for letter in letters:
            if letter in TEXT_CODE:
                decoded_word += TEXT_CODE[letter]
            else:
                decoded_word += "?"

        decoded_message.append(decoded_word)

    return " ".join(decoded_message)