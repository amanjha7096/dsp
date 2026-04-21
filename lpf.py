import numpy as np
import matplotlib.pyplot as plt

# ================================
# Parameters
# ================================
N = 25                     # number of taps
wc = 0.5 * np.pi           # cutoff frequency
M = N - 1

n = np.arange(N)

# ================================
# Ideal impulse response (sinc)
# ================================
hd = np.zeros(N)

for i in range(N):
    if i == M/2:
        hd[i] = wc / np.pi
    else:
        hd[i] = np.sin(wc * (i - M/2)) / (np.pi * (i - M/2))

# ================================
# Windows
# ================================
rect_window = np.ones(N)
hamming_window = np.hamming(N)

# Apply windows
h_rect = hd * rect_window
h_hamm = hd * hamming_window

# ================================
# Frequency response
# ================================
fft_size = 1024

H_rect = np.fft.fft(h_rect, fft_size)
H_hamm = np.fft.fft(h_hamm, fft_size)

# Normalize
H_rect = np.abs(H_rect) / np.max(np.abs(H_rect))
H_hamm = np.abs(H_hamm) / np.max(np.abs(H_hamm))

# Frequency axis (0 to π only)
w = np.linspace(0, np.pi, fft_size//2)

# ================================
# Plotting
# ================================
plt.figure(figsize=(12,8))

# Rectangular Window
plt.subplot(2,1,1)
plt.plot(w, H_rect[:fft_size//2])
plt.title("Frequency Response - Rectangular Window")
plt.xlabel("Frequency (rad/sample)")
plt.ylabel("Normalized Magnitude")
plt.grid()

# Hamming Window
plt.subplot(2,1,2)
plt.plot(w, H_hamm[:fft_size//2])
plt.title("Frequency Response - Hamming Window")
plt.xlabel("Frequency (rad/sample)")
plt.ylabel("Normalized Magnitude")
plt.grid()

plt.tight_layout()
plt.show()