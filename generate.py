"""Recreate the fictional recordings in a new directory. Requires eSpeak."""
import subprocess
import tempfile
import wave
from pathlib import Path

def generate(folder):
    folder.mkdir()
    with tempfile.TemporaryDirectory() as tmp:
        def speak(text, voice):
            path = Path(tmp) / "line.wav"
            subprocess.run(["espeak", "-v", voice, "-s", "150", "-w", str(path), text], check=True)
            with wave.open(str(path)) as stream:
                assert stream.getparams()[:3] == (1, 2, 22050)
                return stream.readframes(stream.getnframes())

        intro = speak("Here is the update from the festival desk.", "en-us")
        snippet = speak("We issued eight hundred passes for the evening show.", "en-us")
        end = speak("We are still waiting on the gate count.", "en-us")
        gate = speak("At eight P M, we had counted five hundred and twenty scans at the east gate.", "en")
        for key, audio in {"A": intro + snippet + end, "B": snippet,
                           "C": snippet, "D": gate}.items():
            with wave.open(str(folder / (key + ".wav")), "wb") as stream:
                stream.setparams((1, 2, 22050, 0, "NONE", "not compressed"))
                stream.writeframes(audio)
        print("Excerpt boundaries in A (seconds)", len(intro)/44100, len(intro+snippet)/44100)

if __name__ == "__main__":
    generate(Path("regenerated"))
