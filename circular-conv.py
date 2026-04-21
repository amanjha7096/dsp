import numpy as np
import matplotlib.pyplot as plt

# Example signals (different lengths)
x = np.array([1, 2, 3, 4])
h = np.array([1, 2, 1])

# ================================
# Step 1: Make equal length
# ================================
N = max(len(x), len(h))

x = np.pad(x, (0, N - len(x)))
h = np.pad(h, (0, N - len(h)))

print("x:", x)
print("h:", h)

# ================================
# Step 2: Circular Convolution
# ================================
y = np.zeros(N)

for n in range(N):
    for k in range(N):
        y[n] += x[k] * h[(n - k) % N]

print("\nCircular Convolution Output:", y)

# ================================
# Step 3: Using FFT (verification)
# ================================
y_fft = np.fft.ifft(np.fft.fft(x) * np.fft.fft(h)).real

print("\nFFT-based Circular Convolution:", y_fft)

# ================================
# Plotting
# ================================
n = np.arange(N)

plt.figure(figsize=(10,8))

plt.subplot(3,1,1)
plt.stem(n, x)
plt.title("Signal x[n]")

plt.subplot(3,1,2)
plt.stem(n, h)
plt.title("Signal h[n]")

plt.subplot(3,1,3)
plt.stem(n, y)
plt.title("Circular Convolution Result")

plt.tight_layout()
plt.show()