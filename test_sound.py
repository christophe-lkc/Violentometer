import numpy as np
import sounddevice as sd

# Parameters
fs = 44100  # Sample rate (Hz)
duration = 1.0  # Duration in seconds
frequency = 440.0  # Frequency of the test tone (A4)

# Generate a sine wave tone
t = np.linspace(0, duration, int(fs * duration), endpoint=False)
audio = 0.5 * np.sin(2 * np.pi * frequency * t)

print("Playing test sound...")
sd.play(audio, fs)
sd.wait()  # Wait until the sound finishes playing
print("Playback complete!")
