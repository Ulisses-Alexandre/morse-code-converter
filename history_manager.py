"""
History manager module.

This module saves, reads, clears, searches, and exports conversion history.
"""

import csv
import json
from datetime import datetime
from pathlib import Path


HISTORY_FOLDER = Path("history")
HISTORY_TXT_FILE = HISTORY_FOLDER / "conversion_history.txt"
HISTORY_CSV_FILE = HISTORY_FOLDER / "conversion_history.csv"
HISTORY_JSON_FILE = HISTORY_FOLDER / "conversion_history.json"


def save_history(conversion_type, input_text, output_text):
    """
    Save one conversion entry to the text history file.
    """
    HISTORY_FOLDER.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(HISTORY_TXT_FILE, "a", encoding="utf-8") as file:
        file.write("=" * 60 + "\n")
        file.write(f"Date and time: {timestamp}\n")
        file.write(f"Conversion type: {conversion_type}\n")
        file.write(f"Input: {input_text}\n")
        file.write(f"Output: {output_text}\n")


def read_history():
    """
    Read the full conversion history as text.
    """
    if not HISTORY_TXT_FILE.exists():
        return "No conversion history found."

    with open(HISTORY_TXT_FILE, "r", encoding="utf-8") as file:
        return file.read()


def clear_history():
    """
    Clear the conversion history.
    """
    HISTORY_FOLDER.mkdir(exist_ok=True)

    with open(HISTORY_TXT_FILE, "w", encoding="utf-8") as file:
        file.write("")


def search_history(keyword):
    """
    Search the conversion history using a keyword.

    The search is case-insensitive.
    """
    history = read_history()

    if history == "No conversion history found.":
        return history

    keyword = keyword.lower().strip()

    if not keyword:
        return history

    entries = history.split("=" * 60)
    matching_entries = []

    for entry in entries:
        if keyword in entry.lower():
            matching_entries.append(entry.strip())

    if not matching_entries:
        return "No matching history entries found."

    return ("\n" + "=" * 60 + "\n").join(matching_entries)


def get_history_entries():
    """
    Return the history as a list of dictionaries.
    """
    history = read_history()

    if history == "No conversion history found." or history.strip() == "":
        return []

    return _parse_history_entries(history)


def export_history_to_csv(csv_path=None):
    """
    Export the conversion history to a CSV file.

    Returns the path of the created CSV file.
    """
    HISTORY_FOLDER.mkdir(exist_ok=True)

    if csv_path is None:
        csv_path = HISTORY_CSV_FILE
    else:
        csv_path = Path(csv_path)

    entries = get_history_entries()

    with open(csv_path, "w", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["date_time", "conversion_type", "input", "output"])

        for entry in entries:
            writer.writerow([
                entry.get("date_time", ""),
                entry.get("conversion_type", ""),
                entry.get("input", ""),
                entry.get("output", "")
            ])

    return csv_path


def export_history_to_json(json_path=None):
    """
    Export the conversion history to a JSON file.

    Returns the path of the created JSON file.
    """
    HISTORY_FOLDER.mkdir(exist_ok=True)

    if json_path is None:
        json_path = HISTORY_JSON_FILE
    else:
        json_path = Path(json_path)

    entries = get_history_entries()

    with open(json_path, "w", encoding="utf-8") as json_file:
        json.dump(entries, json_file, indent=4, ensure_ascii=False)

    return json_path


def _parse_history_entries(history):
    """
    Parse the text history into structured dictionaries.
    """
    raw_entries = history.split("=" * 60)
    parsed_entries = []

    for raw_entry in raw_entries:
        lines = [line.strip() for line in raw_entry.splitlines() if line.strip()]

        if not lines:
            continue

        entry = {}

        for line in lines:
            if line.startswith("Date and time:"):
                entry["date_time"] = line.replace("Date and time:", "", 1).strip()
            elif line.startswith("Conversion type:"):
                entry["conversion_type"] = line.replace("Conversion type:", "", 1).strip()
            elif line.startswith("Input:"):
                entry["input"] = line.replace("Input:", "", 1).strip()
            elif line.startswith("Output:"):
                entry["output"] = line.replace("Output:", "", 1).strip()

        parsed_entries.append(entry)

    return parsed_entries