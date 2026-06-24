"""
Sound player module.

This module plays Morse code sounds on Windows, macOS, and Linux when possible.

It supports:
- configurable speed
- configurable frequency
- configurable volume
- pause and resume
- stop
- progress callbacks for visual animation
"""

import math
import os
import platform
import shutil
import subprocess
import tempfile
import threading
import time
import wave


DEFAULT_DOT_DURATION = 0.15
DEFAULT_FREQUENCY = 700
DEFAULT_VOLUME = 70
SAMPLE_RATE = 44100


class MorseSoundController:
    """
    Controller for Morse sound playback.

    This class makes it possible to start, pause, resume, and stop playback.
    """

    def __init__(self):
        self.stop_event = threading.Event()
        self.pause_event = threading.Event()
        self.thread = None
        self.is_playing = False
        self.is_paused = False

    def start(
        self,
        morse,
        dot_duration=DEFAULT_DOT_DURATION,
        frequency=DEFAULT_FREQUENCY,
        volume=DEFAULT_VOLUME,
        on_symbol=None,
        on_finished=None,
    ):
        """
        Start Morse playback in a background thread.
        """
        self.stop()

        self.stop_event.clear()
        self.pause_event.clear()
        self.is_playing = True
        self.is_paused = False

        self.thread = threading.Thread(
            target=self._play,
            args=(morse, dot_duration, frequency, volume, on_symbol, on_finished),
            daemon=True
        )
        self.thread.start()

    def pause(self):
        """
        Pause playback after the current beep finishes.
        """
        if self.is_playing:
            self.pause_event.set()
            self.is_paused = True

    def resume(self):
        """
        Resume playback.
        """
        self.pause_event.clear()
        self.is_paused = False

    def toggle_pause(self):
        """
        Toggle between pause and resume.
        """
        if self.is_paused:
            self.resume()
        else:
            self.pause()

    def stop(self):
        """
        Stop playback.
        """
        self.stop_event.set()
        self.pause_event.clear()
        self.is_playing = False
        self.is_paused = False

    def _play(self, morse, dot_duration, frequency, volume, on_symbol, on_finished):
        """
        Internal playback loop.
        """
        try:
            _play_morse_sequence(
                morse=morse,
                dot_duration=dot_duration,
                frequency=frequency,
                volume=volume,
                stop_event=self.stop_event,
                pause_event=self.pause_event,
                on_symbol=on_symbol,
            )
        finally:
            self.is_playing = False
            self.is_paused = False

            if on_finished:
                on_finished()


def play_morse_sound(
    morse,
    dot_duration=DEFAULT_DOT_DURATION,
    frequency=DEFAULT_FREQUENCY,
    volume=DEFAULT_VOLUME,
):
    """
    Simple blocking playback function for terminal use.
    """
    stop_event = threading.Event()
    pause_event = threading.Event()

    _play_morse_sequence(
        morse=morse,
        dot_duration=dot_duration,
        frequency=frequency,
        volume=volume,
        stop_event=stop_event,
        pause_event=pause_event,
        on_symbol=None,
    )


def _play_morse_sequence(
    morse,
    dot_duration,
    frequency,
    volume,
    stop_event,
    pause_event,
    on_symbol=None,
):
    """
    Play a Morse sequence one symbol at a time.
    """
    dash_duration = dot_duration * 3
    symbol_pause = dot_duration
    letter_pause = dot_duration * 3
    word_pause = dot_duration * 7

    for index, symbol in enumerate(morse):
        if stop_event.is_set():
            break

        while pause_event.is_set() and not stop_event.is_set():
            time.sleep(0.05)

        if stop_event.is_set():
            break

        if on_symbol:
            on_symbol(symbol, index)

        if symbol == ".":
            _play_tone(dot_duration, frequency, volume)
            _wait_with_stop(symbol_pause, stop_event)

        elif symbol == "-":
            _play_tone(dash_duration, frequency, volume)
            _wait_with_stop(symbol_pause, stop_event)

        elif symbol == " ":
            _wait_with_stop(letter_pause, stop_event)

        elif symbol == "/":
            _wait_with_stop(word_pause, stop_event)


def _play_tone(duration, frequency, volume):
    """
    Play one tone by generating a temporary WAV file.
    """
    wav_path = _create_tone_wav(duration, frequency, volume)

    try:
        system_name = platform.system()

        if system_name == "Windows":
            _play_wav_windows(wav_path)
        else:
            _play_wav_external(wav_path)
    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)


def _play_wav_windows(wav_path):
    """
    Play a WAV file on Windows using winsound.
    """
    import winsound
    winsound.PlaySound(wav_path, winsound.SND_FILENAME)


def _play_wav_external(wav_path):
    """
    Play a WAV file on macOS or Linux using an available audio player.
    """
    player_command = _find_audio_player()

    if player_command is None:
        print("\a")
        return

    subprocess.run(
        [player_command, wav_path],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False
    )


def _find_audio_player():
    """
    Find an available audio player depending on the operating system.
    """
    system_name = platform.system()

    if system_name == "Darwin" and shutil.which("afplay"):
        return "afplay"

    linux_players = ["aplay", "paplay", "ffplay"]

    for player in linux_players:
        if shutil.which(player):
            return player

    return None


def _create_tone_wav(duration, frequency, volume):
    """
    Create a temporary WAV file containing one tone.
    """
    temporary_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    temporary_file.close()

    amplitude = max(0, min(volume, 100)) / 100
    total_samples = int(SAMPLE_RATE * duration)

    with wave.open(temporary_file.name, "w") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(SAMPLE_RATE)

        frames = []

        for sample_index in range(total_samples):
            value = math.sin(2 * math.pi * frequency * sample_index / SAMPLE_RATE)
            sample = int(value * 32767 * amplitude * 0.5)
            frames.append(sample.to_bytes(2, byteorder="little", signed=True))

        wav_file.writeframes(b"".join(frames))

    return temporary_file.name


def _wait_with_stop(duration, stop_event):
    """
    Wait for a duration, but stop early if requested.
    """
    end_time = time.time() + duration

    while time.time() < end_time:
        if stop_event.is_set():
            break

        time.sleep(0.02)