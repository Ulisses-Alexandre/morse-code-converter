"""
Terminal entry point for the Morse Code Converter project.
"""

from morse_converter import text_to_morse, morse_to_text
from sound_player import play_morse_sound
from history_manager import (
    save_history,
    read_history,
    clear_history,
    search_history,
    export_history_to_csv,
    export_history_to_json,
)


def save_to_file(content):
    """
    Save the latest result to a text file.
    """
    filename = input("File name without extension: ").strip()

    if filename == "":
        filename = "morse_result"

    filename += ".txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)

    print(f"Result saved to file: {filename}")


def ask_sound_settings():
    """
    Ask the user for sound speed, frequency, and volume.
    """
    try:
        dot_duration = float(input("Dot duration in seconds, default 0.15: ") or "0.15")
        frequency = int(input("Frequency in Hz, default 700: ") or "700")
        volume = int(input("Volume percentage, default 70: ") or "70")
    except ValueError:
        print("Invalid value. Using default sound settings.")
        dot_duration = 0.15
        frequency = 700
        volume = 70

    return dot_duration, frequency, volume


def menu():
    """
    Display the terminal menu.
    """
    last_result = ""
    last_morse_result = ""

    while True:
        print("\n=== Text and Morse Code Converter ===")
        print("1 - Convert text to Morse")
        print("2 - Convert Morse to text")
        print("3 - Save latest result to a file")
        print("4 - Play latest Morse code as sound")
        print("5 - Show conversion history")
        print("6 - Search conversion history")
        print("7 - Export conversion history to CSV")
        print("8 - Export conversion history to JSON")
        print("9 - Clear conversion history")
        print("10 - Exit")

        option = input("Choose an option: ").strip()

        if option == "1":
            text = input("Enter text: ")
            preserve = input("Preserve international Morse symbols? (y/n): ").lower() == "y"

            last_result = text_to_morse(text, preserve_international=preserve)
            last_morse_result = last_result

            save_history("Text to Morse", text, last_result)

            print("\nMorse code:")
            print(last_result)

        elif option == "2":
            morse = input("Enter Morse code: ")
            last_result = morse_to_text(morse)

            save_history("Morse to Text", morse, last_result)

            print("\nConverted text:")
            print(last_result)

        elif option == "3":
            if last_result:
                save_to_file(last_result)
            else:
                print("There is no result to save yet.")

        elif option == "4":
            if last_morse_result:
                dot_duration, frequency, volume = ask_sound_settings()
                play_morse_sound(last_morse_result, dot_duration, frequency, volume)
            else:
                print("There is no Morse code to play yet.")

        elif option == "5":
            print("\n=== Conversion History ===")
            print(read_history())

        elif option == "6":
            keyword = input("Search keyword: ")
            print("\n=== Search Results ===")
            print(search_history(keyword))

        elif option == "7":
            csv_path = export_history_to_csv()
            print(f"History exported to CSV file: {csv_path}")

        elif option == "8":
            json_path = export_history_to_json()
            print(f"History exported to JSON file: {json_path}")

        elif option == "9":
            clear_history()
            print("Conversion history cleared.")

        elif option == "10":
            print("Program closed.")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    menu()