---- MORSE CODE CONVERTER PROJECT ----

Description:

The "Morse Code Converter" is a modular Python application that converts plain text
into Morse code and Morse code back into plain text as well.

The present project includes two main versions:

1. Terminal version
2. Graphical user interface version

The graphical user interface was built with Tkinter and includes advanced
features such as sound playback, pause and stop controls, visual Morse
animation, dark mode, saved user settings, interface translations, history
management, CSV export, JSON export, and keyboard shortcuts.


Main Features:

- Convert plain text to Morse code.
- Convert Morse code to plain text.
- Use a terminal menu.
- Uses a graphical interface with Tkinter.
- Play Morse code as sound.
- Pause and resume Morse sound playback.
- Stop Morse sound playback.
- Control Morse sound speed.
- Control Morse sound frequency.
- Control Morse sound volume.
- Show a visual Morse animation during playback.
- Enable and disable dark mode.
- Remember the last selected dark mode option.
- Save user preferences in settings.json.
- Change the interface language between English and Portuguese.
- Copy the result to the clipboard.
- Save the result to a text file.
- Save conversion history automatically.
- View conversion history in a table.
- Search conversion history.
- Export conversion history to CSV.
- Export conversion history to JSON.
- Clear conversion history.
- Use keyboard shortcuts.
- Support letters A-Z.
- Support numbers 0-9.
- Support punctuation and symbols.
- Support several international Morse symbols.
- Normalize accented characters when required.
- Run unit tests.
- Builds an executable application with PyInstaller.
- Creates a Windows installer by using Inno Setup.


Project Structure:

MorseCode/
|
|-- main.py
|-- gui.py
|-- morse_converter.py
|-- sound_player.py
|-- history_manager.py
|-- settings_manager.py
|-- translations.py
|-- README.txt
|-- requirements.txt
|-- build_executable.txt
|-- settings.json
|
|-- assets/
|   |-- morse_logo.ico
|
|-- history/
|   |-- conversion_history.txt
|   |-- conversion_history.csv
|   |-- conversion_history.json
|
|-- installer/
|   |-- installer_script.iss
|
|-- tests/
    |-- __init__.py
    |-- test_morse_converter.py


File Descriptions:

main.py
    This file is the MAIN one, and so, it contains the terminal version of the program.

    It displays a menu that allows the user to:
    - convert text to Morse code;
    - convert Morse code to text;
    - save the latest result to a text file;
    - play the latest Morse code as sound;
    - show the conversion history;
    - search the conversion history;
    - export the conversion history to CSV;
    - export the conversion history to JSON;
    - clear the conversion history;
    - exit the program.


gui.py
    This file contains the graphical version of the program.

    It uses Tkinter in order to create a graphical interface with:
    - input and output text areas;
    - conversion buttons;
    - play, pause/resume, and stop buttons;
    - speed, frequency, and volume controls;
    - visual Morse animation;
    - copy and save buttons;
    - history table viewer;
    - history search;
    - CSV export;
    - JSON export;
    - dark mode;
    - language selection;
    - keyboard shortcuts.


morse_converter.py
    This module contains the main Morse code conversion logic.

    It includes:
    - the MORSE_CODE dictionary;
    - the TEXT_CODE reverse dictionary;
    - the normalize_text() function;
    - the text_to_morse() function;
    - the morse_to_text() function.

    This is the core module of the project.


sound_player.py
    This module contains the Morse sound playback logic.

    It supports:
    - configurable speed;
    - configurable frequency;
    - configurable volume;
    - pause and resume;
    - stop playback;
    - progress callbacks used by the GUI animation;
    - generated WAV playback on Windows, macOS, and Linux when possible.


history_manager.py
    This module manages the conversion history.

    It includes functions to:
    - save a conversion;
    - read the full history;
    - clear the history;
    - search the history;
    - return history entries as dictionaries;
    - export the history to CSV;
    - export the history to JSON.


settings_manager.py
    This module manages user preferences.

    It loads and saves settings from:

    settings.json

    It stores:
    - dark mode preference;
    - selected language;
    - dot duration;
    - sound frequency;
    - sound volume;
    - international symbol preservation option.


translations.py
    This module stores interface translations.

    It currently supports:
    - English: en
    - Portuguese: pt

    The gui.py file imports the translate() function from this module.


settings.json
    This file stores user preferences.

    Example content:

    {
        "dark_mode": false,
        "language": "en",
        "dot_duration_ms": 150,
        "frequency_hz": 700,
        "volume_percent": 70,
        "preserve_international": false
    }


requirements.txt
    This file lists project requirements.

    The project does not require external packages to run.

    PyInstaller is optional and only needed if the user wants to create an
    executable application.


build_executable.txt
    This file contains instructions for packaging the project as an executable
    application using PyInstaller.


assets/morse_logo.ico
    This file is the application icon.

    It is optional while running the Python program.

    If the file does not exist, the GUI will still open, but without a custom
    icon.


installer/installer_script.iss
    This file is an Inno Setup script.

    It can be used to create a Windows installer after building the executable
    with PyInstaller.


tests/__init__.py
    This file marks the tests folder as a Python package.

    It can be empty.


tests/test_morse_converter.py
    This file contains unit tests for the main conversion functions.

    It tests:
    - text to Morse conversion;
    - Morse to text conversion;
    - multiple-word conversion;
    - number conversion;
    - punctuation conversion;
    - unknown character handling;
    - invalid Morse symbol handling;
    - accented character normalization;
    - international Morse symbol support.


Requirements:

- Python 3.x

No external Python packages are required in order to run the application.

The project uses only Python standard libraries, including:
- tkinter
- tkinter.ttk
- threading
- unicodedata
- pathlib
- datetime
- csv
- json
- math
- os
- platform
- shutil
- subprocess
- tempfile
- time
- wave
- unittest

Optional:
- pyinstaller

PyInstaller is only required if you want to package the project as an
executable application.

Optional for Windows installer:
- Inno Setup


Important Note About Tkinter:

Tkinter is usually included with standard Python installations.

If the graphical interface does not open, make sure your Python installation
includes Tkinter support.


How to Run the Terminal Version:

Open a terminal or PowerShell window inside the project folder.

Run:

python main.py

The terminal menu contains the following options:

1 - Convert text to Morse
2 - Convert Morse to text
3 - Save latest result to a file
4 - Play latest Morse code as sound
5 - Show conversion history
6 - Search conversion history
7 - Export conversion history to CSV
8 - Export conversion history to JSON
9 - Clear conversion history
10 - Exit


How to Run the Graphical Version:

Open a terminal or PowerShell window inside the project folder.

Run:

python gui.py

A graphical window will open.


Graphical Interface Buttons:

Text -> Morse
    Converts the text from the input box into Morse code.

Morse -> Text
    Converts Morse code from the input box into plain text.

Play
    Plays the latest Morse code result as sound.

Pause / Resume
    Pauses or resumes Morse sound playback.

Stop
    Stops Morse sound playback.

Copy
    Copies the output result to the clipboard.

Save
    Saves the output result to a text file.

Show History
    Opens a table with the conversion history.

Export CSV
    Exports the conversion history to a CSV file.

Export JSON
    Exports the conversion history to a JSON file.

Clear History
    Clears the saved conversion history.

Clear Fields
    Clears the input and output text boxes.

Dark Mode / Light Mode
    Enables or disables dark mode.


Speed, Frequency, and Volume Controls:

Dot duration in ms
    Controls the speed of Morse sound playback.

    A smaller value makes the Morse sound faster.
    A larger value makes the Morse sound slower.

    Default value:
    150 ms

Frequency in Hz
    Controls the pitch of the Morse sound.

    A lower value creates a deeper sound.
    A higher value creates a higher sound.

    Default value:
    700 Hz

Volume %
    Controls the sound volume.

    Default value:
    70%


Visual Morse Animation:

The graphical interface includes a Morse animation area.

When the user clicks Play, the program highlights each Morse symbol while it
is being played.

This makes it easier to follow the sound visually.


Dark Mode:

The graphical interface includes a Dark Mode button.

When dark mode is enabled:
- the background becomes darker;
- the text becomes lighter;
- buttons and input fields change colors.

The same button can be used to return to light mode.

The dark mode preference is saved automatically in:

settings.json


Language Selection:

The graphical interface supports two languages:

en
    English

pt
    Portuguese

The selected language is saved automatically in:

settings.json


Saved Settings:

User preferences are saved in:

settings.json

The program saves:
- dark mode state;
- selected language;
- dot duration;
- sound frequency;
- sound volume;
- international symbol preservation option.

This allows the application to remember preferences between runs.


Keyboard Shortcuts:

Ctrl + M
    Convert text to Morse.

Ctrl + T
    Convert Morse to text.

Ctrl + P
    Play Morse sound.

Ctrl + Space
    Pause or resume Morse sound playback.

Ctrl + Q
    Stop Morse sound playback.

Ctrl + S
    Save result.

Ctrl + C
    Copy result.

Ctrl + D
    Toggle dark mode.

Ctrl + H
    Show history.

Ctrl + E
    Export history to CSV.

Ctrl + L
    Clear input and output fields.


How to Write Morse Code:

When writing Morse code manually:

- separate letters with spaces;
- separate words with a slash (/).

Correct example:

.... . .-.. .-.. --- / .-- --- .-. .-.. -..

This means:

HELLO WORLD


Examples:


Example 1: Text to Morse

Input:
Hello

Output:
.... . .-.. .-.. ---


Example 2: Text with multiple words

Input:
Hello World

Output:
.... . .-.. .-.. --- / .-- --- .-. .-.. -..


Example 3: Morse to Text

Input:
.... . .-.. .-.. ---

Output:
HELLO


Example 4: Text with numbers

Input:
Room 101

Output:
.-. --- --- -- / .---- ----- .----


Example 5: Text with punctuation

Input:
Hi!

Output:
.... .. -.-.--


Example 6: Text with accented characters

Input:
Olá

Output:
--- .-.. .-

By default, accented characters are normalized before conversion.

For example:
á becomes A
é becomes E
í becomes I
ó becomes O
ú becomes U
ç becomes C


International Morse Symbols:

The project supports several international Morse symbols.

Examples include:

À
Å
Ä
Ą
Æ
Ć
Ĉ
Ç
Ð
É
È
Ę
Ĝ
Ĥ
Ĵ
Ł
Ń
Ñ
Ó
Ö
Ø
Ś
Ŝ
Š
Þ
Ü
Ŭ
Ź
Ż
Ž
¿
¡


Preserve International Morse Symbols:

The graphical version includes this option:

Preserve international Morse symbols

If this option is disabled:
    accented characters are normalized.

    Example:
    Olá becomes OLA

If this option is enabled:
    supported international characters are preserved and converted using
    their own Morse symbols.

    Example:
    Ñ becomes --.--


Supported Characters:

The project supports:

Letters:
A B C D E F G H I J K L M N O P Q R S T U V W X Y Z

Numbers:
0 1 2 3 4 5 6 7 8 9

Standard symbols:
. , ? ' ! / ( ) & : ; = + - _ " $ @

International symbols:
À Å Ä Ą Æ Ć Ĉ Ç Ð É È Ę Ĝ Ĥ Ĵ Ł Ń Ñ Ó Ö Ø Ś Ŝ Š Þ Ü Ŭ Ź Ż Ž ¿ ¡


Unknown Characters:

If the user enters a character that is not supported, the program represents it
as:

[?]

Example:

Input:
Hello 😊

Output:
.... . .-.. .-.. --- / [?]


Invalid Morse Symbols:

If the user enters an invalid Morse symbol, the program represents it as:

?

Example:

Input:
.... invalid

Output:
H?


Sound Support:

The program plays Morse code by generating short WAV sounds.

The system attempts to play these sounds using available playback methods.

Windows:
    Uses the winsound module.

macOS:
    Tries to use an available audio player such as afplay.

Linux:
    Tries to use an available audio player such as:
    - aplay
    - paplay
    - ffplay

If no compatible audio player is found, the program uses the terminal bell as
a fallback.


Conversion History:

Every conversion is saved automatically.

The default history text file is:

history/conversion_history.txt

Each history entry includes:
- date and time;
- conversion type;
- input;
- output.

The history can be viewed from:
- the terminal menu;
- the graphical interface using the Show History button.

The history can be cleared from:
- the terminal menu;
- the graphical interface using the Clear History button.


History Table:

In the graphical interface, history is displayed in a table.

The table contains:
- date and time;
- conversion type;
- input;
- output.

This makes the history easier to read than plain text.


History Search:

The graphical version includes a search field for the conversion history.

The terminal version also includes a search option.

The search is case-insensitive.

Example:
Searching for:

hello

can find entries containing:
Hello
HELLO
hello


CSV Export:

The conversion history can be exported to CSV.

The default CSV file is:

history/conversion_history.csv

The CSV file contains the following columns:

date_time
conversion_type
input
output

In the graphical version, the user can choose where to save the CSV file.

In the terminal version, the CSV file is saved to the default history folder.


JSON Export:

The conversion history can also be exported to JSON.

The default JSON file is:

history/conversion_history.json

The JSON file stores the history as a list of objects.

Each object contains:
- date_time;
- conversion_type;
- input;
- output.


How to Run Unit Tests:

Open a terminal or PowerShell window inside the project folder.

Run:

python -m unittest discover -s tests -p "test_*.py"

Expected result:

Ran 10 tests in 0.002s

OK

The exact execution time may be different.


Alternative Test Command:

If the tests folder contains an __init__.py file, you can also run:

python -m unittest tests.test_morse_converter


Common Test Problems:

Problem:
Ran 0 tests in 0.000s

Possible causes:
- the tests folder does not exist;
- the test file is not inside the tests folder;
- the test file name does not start with test_;
- the test methods do not start with test_;
- the command was executed from the wrong folder.

Recommended command:

python -m unittest discover -s tests -p "test_*.py"


How to Package as an Executable:

The project can be packaged as an executable application using PyInstaller.

First, install PyInstaller:

pip install pyinstaller

To build the graphical version, run:

pyinstaller --onefile --windowed --icon=assets/morse_logo.ico --name MorseCodeConverter gui.py

After the build finishes, the executable will be inside the dist folder.

On Windows, the executable will usually be:

dist/MorseCodeConverter.exe

If you do not have the icon file, run:

pyinstaller --onefile --windowed --name MorseCodeConverter gui.py

To build the terminal version, run:

pyinstaller --onefile --name MorseCodeTerminal main.py

Useful rebuild command:

pyinstaller --clean --onefile --windowed --icon=assets/morse_logo.ico --name MorseCodeConverter gui.py

More detailed instructions are available in:

build_executable.txt


How to Create a Windows Installer:

After creating the executable with PyInstaller, you can create an installer
using Inno Setup.

Steps:

1. Install Inno Setup on Windows.

2. Build the executable:

   pyinstaller --onefile --windowed --icon=assets/morse_logo.ico --name MorseCodeConverter gui.py

3. Open this file in Inno Setup Compiler:

   installer/installer_script.iss

4. Compile the script.

The installer will be created in the installer output folder.


Common Import Problem:

If you get this error:

ImportError: cannot import name 'translate' from 'translations'

Make sure the file translations.py contains this function:

def translate(language, key):
    return TRANSLATIONS.get(language, TRANSLATIONS["en"]).get(
        key,
        TRANSLATIONS["en"].get(key, key)
    )

Also make sure the file is called exactly:

translations.py


How the Program Works:

The project is divided into modules.

The main conversion logic is in:

morse_converter.py

This module uses a dictionary called MORSE_CODE.

Example:

"A": ".-"
"B": "-..."
"C": "-.-."

To convert text to Morse code, the program:
1. receives the input text;
2. optionally normalizes accented characters;
3. converts the text to uppercase;
4. checks each character in the MORSE_CODE dictionary;
5. adds the corresponding Morse code to a list;
6. joins the list into one final string.

To convert Morse code to text, the program uses another dictionary called
TEXT_CODE.

TEXT_CODE is created automatically by reversing MORSE_CODE.

Example:

".-": "A"
"-...": "B"
"-.-.": "C"

This allows the program to translate Morse symbols back into normal text.


Main Python Concepts Used:

This project uses several important Python programming concepts:

- variables;
- dictionaries;
- lists;
- loops;
- conditional statements;
- functions;
- modules;
- imports;
- file handling;
- paths with pathlib;
- date and time handling;
- text normalization;
- graphical interfaces with Tkinter;
- ttk tables;
- buttons and events;
- clipboard handling;
- dark mode styling;
- settings management with JSON;
- translations;
- sound playback;
- sound generation;
- speed, frequency, and volume control;
- temporary files;
- WAV file generation;
- threading;
- CSV file handling;
- JSON file handling;
- search functionality;
- keyboard shortcuts;
- unit testing with unittest;
- packaging with PyInstaller;
- Windows installer creation with Inno Setup.


Possible Future Improvements:

Possible future improvements include:

- adding more interface languages;
- adding a real-time Morse visualizer using Canvas;
- adding a volume mute button;
- saving the window size and position;
- exporting history to PDF;
- adding a favorites system;
- adding a training mode for learning Morse code;
- adding a quiz mode;
- adding custom themes;
- improving the installer with license and README screens.


Author: Developed as a Python learning project.

Purpose:

This project was created with the objective of practicing Python programming by building a complete
application with both terminal and graphical interfaces.
