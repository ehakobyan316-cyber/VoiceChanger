import sounddevice as sd
import soundfile as sf
import numpy as np
from scipy.signal import resample

fs = 44100
seconds = 5

print("Խոսա հիմա...")

audio = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
sd.wait()

sf.write("record.wav", audio, fs)

print("1 - Robot")
print("2 - Deep Voice")
print("3 - Chipmunk")

choice = input("Ընտրիր effect-ը: ")

audio = audio.flatten()

if choice == "1":
    # Robot effect
    t = np.linspace(0, seconds, len(audio))
    carrier = np.sin(2 * np.pi * 30 * t)
    modified = audio * carrier

elif choice == "2":
    # Deep voice
    modified = resample(audio, int(len(audio) * 0.7))
    modified = np.pad(modified, (0, len(audio)-len(modified)))

elif choice == "3":
    # Chipmunk
    modified = resample(audio, int(len(audio) * 1.5))
    modified = modified[:len(audio)]

else:
    modified = audio

sf.write("output.wav", modified, fs)

print("Պատրաստ է -> output.wav")

import os
os.system("start output.wav")