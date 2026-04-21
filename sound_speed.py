import numpy as np
import soundfile as sf
import sounddevice as sd

# Read audio file
signal, fs = sf.read("input.wav")

print("Sampling Rate:", fs)

# ================================
# 1. Play Original Signal
# ================================
print("Playing Original...")
sd.play(signal, fs)
sd.wait()

# ================================
# 2. 2x Speed (Faster)
# ================================
# Take every 2nd sample
fast_signal = signal[::2]

print("Playing 2x Speed...")
sd.play(fast_signal, fs)
sd.wait()

# ================================
# 3. 0.5x Speed (Slower)
# ================================
# Repeat samples (simple upsampling)
slow_signal = np.repeat(signal, 2, axis=0)

print("Playing 0.5x Speed...")
sd.play(slow_signal, fs)
sd.wait()

# ================================
# 4. Save Outputs (Optional)
# ================================
sf.write("fast.wav", fast_signal, fs)
sf.write("slow.wav", slow_signal, fs)