"""
Graphical interface for the Morse Code Converter project.
"""

import tkinter as tk
from tkinter import messagebox, filedialog, ttk

from morse_converter import text_to_morse, morse_to_text
from sound_player import MorseSoundController
from history_manager import (
    save_history,
    clear_history,
    search_history,
    get_history_entries,
    export_history_to_csv,
    export_history_to_json,
)
from settings_manager import load_settings, save_settings
from translations import translate


last_morse_result = ""
settings = load_settings()
sound_controller = MorseSoundController()


LIGHT_THEME = {
    "window_bg": "#f4f4f4",
    "frame_bg": "#f4f4f4",
    "text_bg": "#ffffff",
    "text_fg": "#111111",
    "button_bg": "#e6e6e6",
    "button_fg": "#111111",
    "label_fg": "#111111",
    "animation_active": "#2b77d0",
}

DARK_THEME = {
    "window_bg": "#1e1e1e",
    "frame_bg": "#1e1e1e",
    "text_bg": "#2d2d2d",
    "text_fg": "#f2f2f2",
    "button_bg": "#3a3a3a",
    "button_fg": "#f2f2f2",
    "label_fg": "#f2f2f2",
    "animation_active": "#7ab7ff",
}


def tr(key):
    """
    Translate a text key using the current language.
    """
    return translate(language_var.get(), key)


def get_dot_duration():
    """
    Get dot duration from the speed scale.
    """
    return speed_scale.get() / 1000


def get_frequency():
    """
    Get sound frequency from the frequency scale.
    """
    return frequency_scale.get()


def get_volume():
    """
    Get sound volume from the volume scale.
    """
    return volume_scale.get()


def save_current_settings():
    """
    Save current user preferences to settings.json.
    """
    settings_to_save = {
        "dark_mode": dark_mode_var.get(),
        "language": language_var.get(),
        "dot_duration_ms": speed_scale.get(),
        "frequency_hz": frequency_scale.get(),
        "volume_percent": volume_scale.get(),
        "preserve_international": preserve_international_var.get(),
    }

    save_settings(settings_to_save)


def convert_text_to_morse():
    """
    Convert text from the input box into Morse code.
    """
    global last_morse_result

    text = input_text.get("1.0", tk.END).strip()
    preserve = preserve_international_var.get()

    result = text_to_morse(text, preserve_international=preserve)

    last_morse_result = result

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, result)

    update_animation_text(result)
    save_history("Text to Morse", text, result)
    save_current_settings()


def convert_morse_to_text():
    """
    Convert Morse code from the input box into plain text.
    """
    morse = input_text.get("1.0", tk.END).strip()
    result = morse_to_text(morse)

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, result)

    save_history("Morse to Text", morse, result)
    save_current_settings()


def save_result():
    """
    Save the output result to a text file.
    """
    result = output_text.get("1.0", tk.END).strip()

    if not result:
        messagebox.showwarning(tr("warning"), tr("no_result_save"))
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")]
    )

    if file_path:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(result)

        messagebox.showinfo(tr("success"), tr("saved_success"))


def copy_result():
    """
    Copy the output result to the clipboard.
    """
    result = output_text.get("1.0", tk.END).strip()

    if not result:
        messagebox.showwarning(tr("warning"), tr("no_result_copy"))
        return

    window.clipboard_clear()
    window.clipboard_append(result)
    window.update()

    messagebox.showinfo(tr("copied_title"), tr("copied"))


def play_sound_from_gui():
    """
    Play the latest Morse result.
    """
    if not last_morse_result:
        messagebox.showwarning(tr("warning"), tr("no_morse_play"))
        return

    save_current_settings()
    reset_animation_highlight()
    pause_button.configure(text=tr("pause"))

    sound_controller.start(
        morse=last_morse_result,
        dot_duration=get_dot_duration(),
        frequency=get_frequency(),
        volume=get_volume(),
        on_symbol=schedule_animation_update,
        on_finished=schedule_animation_finished,
    )


def pause_or_resume_sound():
    """
    Pause or resume Morse sound playback.
    """
    sound_controller.toggle_pause()

    if sound_controller.is_paused:
        pause_button.configure(text=tr("resume"))
    else:
        pause_button.configure(text=tr("pause"))


def stop_sound():
    """
    Stop Morse sound playback.
    """
    sound_controller.stop()
    pause_button.configure(text=tr("pause"))
    reset_animation_highlight()


def schedule_animation_update(symbol, index):
    """
    Schedule a visual animation update from the sound thread.
    """
    window.after(0, lambda: highlight_animation_symbol(index))


def schedule_animation_finished():
    """
    Schedule visual cleanup after sound playback finishes.
    """
    window.after(0, reset_animation_highlight)


def update_animation_text(morse):
    """
    Update the visual Morse animation text.
    """
    animation_text.configure(state="normal")
    animation_text.delete("1.0", tk.END)
    animation_text.insert(tk.END, morse)
    animation_text.configure(state="disabled")


def highlight_animation_symbol(index):
    """
    Highlight the Morse symbol currently being played.
    """
    reset_animation_highlight()

    start = f"1.0+{index}c"
    end = f"1.0+{index + 1}c"

    animation_text.configure(state="normal")
    animation_text.tag_add("active_symbol", start, end)
    animation_text.configure(state="disabled")


def reset_animation_highlight():
    """
    Remove all Morse animation highlights.
    """
    animation_text.configure(state="normal")
    animation_text.tag_remove("active_symbol", "1.0", tk.END)
    animation_text.configure(state="disabled")


def show_history():
    """
    Show conversion history in a table.
    """
    open_history_table(get_history_entries(), tr("history_title"))


def search_history_from_gui():
    """
    Search the conversion history using the keyword from the search field.
    """
    keyword = search_entry.get().strip()

    if not keyword:
        open_history_table(get_history_entries(), tr("history_title"))
        return

    search_text = search_history(keyword)

    if search_text in ("No conversion history found.", "No matching history entries found."):
        messagebox.showinfo(tr("history_search_results"), search_text)
        return

    entries = []
    current = {}

    for line in search_text.splitlines():
        line = line.strip()

        if line.startswith("Date and time:"):
            current = {"date_time": line.replace("Date and time:", "", 1).strip()}
        elif line.startswith("Conversion type:"):
            current["conversion_type"] = line.replace("Conversion type:", "", 1).strip()
        elif line.startswith("Input:"):
            current["input"] = line.replace("Input:", "", 1).strip()
        elif line.startswith("Output:"):
            current["output"] = line.replace("Output:", "", 1).strip()
            entries.append(current)

    open_history_table(entries, tr("history_search_results"))


def open_history_table(entries, title):
    """
    Open a new window containing history entries in a table.
    """
    history_window = tk.Toplevel(window)
    history_window.title(title)
    history_window.geometry("900x450")

    columns = ("date_time", "conversion_type", "input", "output")

    tree = ttk.Treeview(history_window, columns=columns, show="headings")
    tree.heading("date_time", text="Date and time")
    tree.heading("conversion_type", text="Conversion type")
    tree.heading("input", text="Input")
    tree.heading("output", text="Output")

    tree.column("date_time", width=150)
    tree.column("conversion_type", width=140)
    tree.column("input", width=280)
    tree.column("output", width=280)

    scrollbar = ttk.Scrollbar(history_window, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)

    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    for entry in entries:
        tree.insert(
            "",
            tk.END,
            values=(
                entry.get("date_time", ""),
                entry.get("conversion_type", ""),
                entry.get("input", ""),
                entry.get("output", ""),
            )
        )


def clear_history_from_gui():
    """
    Clear the conversion history from the graphical interface.
    """
    answer = messagebox.askyesno(
        tr("confirm"),
        tr("confirm_clear_history")
    )

    if answer:
        clear_history()
        messagebox.showinfo(tr("success"), tr("history_cleared"))


def export_history_from_gui_csv():
    """
    Export conversion history to CSV from the graphical interface.
    """
    file_path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv")]
    )

    if file_path:
        export_history_to_csv(file_path)
        messagebox.showinfo(tr("success"), tr("csv_exported"))


def export_history_from_gui_json():
    """
    Export conversion history to JSON from the graphical interface.
    """
    file_path = filedialog.asksaveasfilename(
        defaultextension=".json",
        filetypes=[("JSON files", "*.json")]
    )

    if file_path:
        export_history_to_json(file_path)
        messagebox.showinfo(tr("success"), tr("json_exported"))


def clear_fields():
    """
    Clear both input and output text boxes.
    """
    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)
    update_animation_text("")


def toggle_dark_mode():
    """
    Enable or disable dark mode.
    """
    dark_mode_var.set(not dark_mode_var.get())
    apply_selected_theme()
    save_current_settings()


def apply_selected_theme():
    """
    Apply the selected color theme.
    """
    if dark_mode_var.get():
        apply_theme(DARK_THEME)
        dark_mode_button.configure(text=tr("light_mode"))
    else:
        apply_theme(LIGHT_THEME)
        dark_mode_button.configure(text=tr("dark_mode"))


def apply_theme(theme):
    """
    Apply a color theme to the graphical interface.
    """
    window.configure(bg=theme["window_bg"])
    main_frame.configure(bg=theme["frame_bg"])
    button_frame.configure(bg=theme["frame_bg"])
    options_frame.configure(bg=theme["frame_bg"])
    search_frame.configure(bg=theme["frame_bg"])
    animation_frame.configure(bg=theme["frame_bg"])

    for label in labels:
        label.configure(bg=theme["frame_bg"], fg=theme["label_fg"])

    for widget in [input_text, output_text, search_entry, animation_text]:
        widget.configure(
            bg=theme["text_bg"],
            fg=theme["text_fg"],
            insertbackground=theme["text_fg"]
        )

    animation_text.tag_configure(
        "active_symbol",
        background=theme["animation_active"],
        foreground="#ffffff"
    )

    for button in buttons:
        button.configure(
            bg=theme["button_bg"],
            fg=theme["button_fg"],
            activebackground=theme["button_bg"],
            activeforeground=theme["button_fg"]
        )

    preserve_checkbox.configure(
        bg=theme["frame_bg"],
        fg=theme["label_fg"],
        selectcolor=theme["text_bg"],
        activebackground=theme["frame_bg"],
        activeforeground=theme["label_fg"]
    )

    for scale in [speed_scale, frequency_scale, volume_scale]:
        scale.configure(
            bg=theme["frame_bg"],
            fg=theme["label_fg"],
            highlightbackground=theme["frame_bg"]
        )

    language_menu.configure(
        bg=theme["button_bg"],
        fg=theme["button_fg"],
        activebackground=theme["button_bg"],
        activeforeground=theme["button_fg"]
    )


def change_language(*args):
    """
    Update all interface text after language changes.
    """
    update_interface_text()
    save_current_settings()


def update_interface_text():
    """
    Apply translated text to the interface.
    """
    window.title(tr("app_title"))
    title_label.configure(text=tr("main_title"))
    input_label.configure(text=tr("input"))
    output_label.configure(text=tr("output"))
    animation_label.configure(text=tr("animation_label"))
    search_label.configure(text=tr("search_history"))
    language_label.configure(text=tr("language"))

    preserve_checkbox.configure(text=tr("preserve_international"))
    speed_scale.configure(label=tr("dot_duration"))
    frequency_scale.configure(label=tr("frequency"))
    volume_scale.configure(label=tr("volume"))

    text_to_morse_button.configure(text=tr("text_to_morse"))
    morse_to_text_button.configure(text=tr("morse_to_text"))
    play_button.configure(text=tr("play"))
    pause_button.configure(text=tr("pause"))
    stop_button.configure(text=tr("stop"))
    copy_button.configure(text=tr("copy"))
    save_button.configure(text=tr("save"))
    history_button.configure(text=tr("show_history"))
    export_csv_button.configure(text=tr("export_csv"))
    export_json_button.configure(text=tr("export_json"))
    clear_history_button.configure(text=tr("clear_history"))
    clear_button.configure(text=tr("clear_fields"))
    search_button.configure(text=tr("search"))
    help_label.configure(text=tr("shortcuts"))

    if dark_mode_var.get():
        dark_mode_button.configure(text=tr("light_mode"))
    else:
        dark_mode_button.configure(text=tr("dark_mode"))


def setup_keyboard_shortcuts():
    """
    Configure keyboard shortcuts.
    """
    window.bind("<Control-m>", lambda event: convert_text_to_morse())
    window.bind("<Control-t>", lambda event: convert_morse_to_text())
    window.bind("<Control-s>", lambda event: save_result())
    window.bind("<Control-c>", lambda event: copy_result())
    window.bind("<Control-p>", lambda event: play_sound_from_gui())
    window.bind("<Control-space>", lambda event: pause_or_resume_sound())
    window.bind("<Control-q>", lambda event: stop_sound())
    window.bind("<Control-l>", lambda event: clear_fields())
    window.bind("<Control-d>", lambda event: toggle_dark_mode())
    window.bind("<Control-h>", lambda event: show_history())
    window.bind("<Control-e>", lambda event: export_history_from_gui_csv())


def on_settings_change(value=None):
    """
    Save settings when a slider or option changes.
    """
    save_current_settings()


window = tk.Tk()

dark_mode_var = tk.BooleanVar(value=settings.get("dark_mode", False))
language_var = tk.StringVar(value=settings.get("language", "en"))
preserve_international_var = tk.BooleanVar(
    value=settings.get("preserve_international", False)
)

window.title(tr("app_title"))
window.geometry("980x820")
window.minsize(900, 720)

try:
    window.iconbitmap("assets/morse_logo.ico")
except tk.TclError:
    pass

main_frame = tk.Frame(window, padx=18, pady=18)
main_frame.pack(fill="both", expand=True)

title_label = tk.Label(
    main_frame,
    text="",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=(0, 12))

input_label = tk.Label(main_frame, text="", font=("Arial", 11, "bold"))
input_label.pack(anchor="w")

input_text = tk.Text(main_frame, height=7, width=100, font=("Consolas", 11))
input_text.pack(pady=5, fill="x")

options_frame = tk.Frame(main_frame)
options_frame.pack(fill="x", pady=8)

preserve_checkbox = tk.Checkbutton(
    options_frame,
    text="",
    variable=preserve_international_var,
    command=save_current_settings
)
preserve_checkbox.grid(row=0, column=0, sticky="w", padx=5)

speed_scale = tk.Scale(
    options_frame,
    from_=50,
    to=400,
    orient="horizontal",
    label="",
    length=210
)
speed_scale.set(settings.get("dot_duration_ms", 150))
speed_scale.grid(row=0, column=1, padx=10)

frequency_scale = tk.Scale(
    options_frame,
    from_=300,
    to=1200,
    orient="horizontal",
    label="",
    length=210
)
frequency_scale.set(settings.get("frequency_hz", 700))
frequency_scale.grid(row=0, column=2, padx=10)

volume_scale = tk.Scale(
    options_frame,
    from_=0,
    to=100,
    orient="horizontal",
    label="",
    length=180
)
volume_scale.set(settings.get("volume_percent", 70))
volume_scale.grid(row=0, column=3, padx=10)

speed_scale.configure(command=on_settings_change)
frequency_scale.configure(command=on_settings_change)
volume_scale.configure(command=on_settings_change)

language_label = tk.Label(options_frame, text="")
language_label.grid(row=0, column=4, padx=(20, 5))

language_menu = tk.OptionMenu(
    options_frame,
    language_var,
    "en",
    "pt",
    command=change_language
)
language_menu.grid(row=0, column=5, padx=5)

button_frame = tk.Frame(main_frame)
button_frame.pack(pady=12)

text_to_morse_button = tk.Button(
    button_frame,
    text="",
    command=convert_text_to_morse,
    width=16
)
text_to_morse_button.grid(row=0, column=0, padx=5, pady=5)

morse_to_text_button = tk.Button(
    button_frame,
    text="",
    command=convert_morse_to_text,
    width=16
)
morse_to_text_button.grid(row=0, column=1, padx=5, pady=5)

play_button = tk.Button(
    button_frame,
    text="",
    command=play_sound_from_gui,
    width=16
)
play_button.grid(row=0, column=2, padx=5, pady=5)

pause_button = tk.Button(
    button_frame,
    text="",
    command=pause_or_resume_sound,
    width=16
)
pause_button.grid(row=0, column=3, padx=5, pady=5)

stop_button = tk.Button(
    button_frame,
    text="",
    command=stop_sound,
    width=16
)
stop_button.grid(row=0, column=4, padx=5, pady=5)

copy_button = tk.Button(
    button_frame,
    text="",
    command=copy_result,
    width=16
)
copy_button.grid(row=1, column=0, padx=5, pady=5)

save_button = tk.Button(
    button_frame,
    text="",
    command=save_result,
    width=16
)
save_button.grid(row=1, column=1, padx=5, pady=5)

history_button = tk.Button(
    button_frame,
    text="",
    command=show_history,
    width=16
)
history_button.grid(row=1, column=2, padx=5, pady=5)

export_csv_button = tk.Button(
    button_frame,
    text="",
    command=export_history_from_gui_csv,
    width=16
)
export_csv_button.grid(row=1, column=3, padx=5, pady=5)

export_json_button = tk.Button(
    button_frame,
    text="",
    command=export_history_from_gui_json,
    width=16
)
export_json_button.grid(row=1, column=4, padx=5, pady=5)

clear_history_button = tk.Button(
    button_frame,
    text="",
    command=clear_history_from_gui,
    width=16
)
clear_history_button.grid(row=2, column=0, padx=5, pady=5)

clear_button = tk.Button(
    button_frame,
    text="",
    command=clear_fields,
    width=16
)
clear_button.grid(row=2, column=1, padx=5, pady=5)

dark_mode_button = tk.Button(
    button_frame,
    text="",
    command=toggle_dark_mode,
    width=16
)
dark_mode_button.grid(row=2, column=2, padx=5, pady=5)

search_frame = tk.Frame(main_frame)
search_frame.pack(fill="x", pady=8)

search_label = tk.Label(search_frame, text="")
search_label.grid(row=0, column=0, padx=5)

search_entry = tk.Entry(search_frame, width=45)
search_entry.grid(row=0, column=1, padx=5)

search_button = tk.Button(
    search_frame,
    text="",
    command=search_history_from_gui,
    width=15
)
search_button.grid(row=0, column=2, padx=5)

output_label = tk.Label(main_frame, text="", font=("Arial", 11, "bold"))
output_label.pack(anchor="w", pady=(10, 0))

output_text = tk.Text(main_frame, height=8, width=100, font=("Consolas", 11))
output_text.pack(pady=5, fill="x")

animation_frame = tk.Frame(main_frame)
animation_frame.pack(fill="x", pady=8)

animation_label = tk.Label(animation_frame, text="", font=("Arial", 11, "bold"))
animation_label.pack(anchor="w")

animation_text = tk.Text(animation_frame, height=3, width=100, font=("Consolas", 14))
animation_text.pack(pady=5, fill="x")
animation_text.configure(state="disabled")

help_label = tk.Label(
    main_frame,
    text="",
    font=("Arial", 9)
)
help_label.pack(pady=8)

labels = [
    title_label,
    input_label,
    output_label,
    help_label,
    search_label,
    animation_label,
    language_label,
]

buttons = [
    text_to_morse_button,
    morse_to_text_button,
    play_button,
    pause_button,
    stop_button,
    copy_button,
    save_button,
    history_button,
    export_csv_button,
    export_json_button,
    clear_history_button,
    clear_button,
    dark_mode_button,
    search_button,
]

update_interface_text()
apply_selected_theme()
setup_keyboard_shortcuts()

window.mainloop()