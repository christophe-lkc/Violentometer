import matplotlib.pyplot as plt
import numpy as np
import sounddevice as sd

# Recording parameters
duration = 5.0  # Duration of recording in seconds
fs = 44100  # Sample rate

print(
    f"Recording for {duration} seconds... Speak or make a sound into your USB"
    " mic!"
)
audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="float32")
sd.wait()  # Wait until the recording finishes
print("Recording complete! Generating spectrogram...")

# Flatten the audio array to 1D
audio = audio.flatten()

# Plot the spectrogram
plt.figure(figsize=(10, 6))
plt.specgram(audio, Fs=fs, NFFT=1024, noverlap=512, cmap="inferno")
plt.title("USB Microphone Audio Spectrogram")
plt.xlabel("Time (seconds)")
plt.ylabel("Frequency (Hz)")
plt.colorbar(label="Intensity (dB)")
plt.tight_layout()
plt.show()