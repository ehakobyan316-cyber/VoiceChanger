import sounddevice as sd
import soundfile as sf
import numpy as np
from scipy.signal import resample
import os

fs = 44100
seconds = 5

print("Խոսա հիմա...")
audio = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
sd.wait()

audio = audio.flatten()

print("""
1 - Deep (տղամարդու բնական)
2 - Female (ավելի բնական)
3 - Robot (մեղմ)
4 - Radio (ֆիլտր)
""")

choice = input("Ընտրիր: ")

if choice == "1":
    # քիչ փոփոխություն = բնական ձայն
    modified = resample(audio, int(len(audio) * 0.85))
    modified = np.pad(modified, (0, len(audio)-len(modified)))

elif choice == "2":
    # ավելի քիչ extreme pitch
    modified = resample(audio, int(len(audio) * 1.2))
    modified = modified[:len(audio)]

elif choice == "3":
    t = np.linspace(0, seconds, len(audio))
    carrier = np.sin(2 * np.pi * 120 * t)  # ավելի բնական robot
    modified = audio * (0.7 + 0.3 * carrier)

elif choice == "4":
    # radio filter
    modified = np.convolve(audio, np.ones(10)/10, mode='same')

else:
    modified = audio

sf.write("output.wav", modified, fs)
print("Պատրաստ է -> output.wav")
os.system("start output.wav")