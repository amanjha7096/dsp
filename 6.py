import numpy as np

# ================================
# Input signal (N = 8)
# ================================
x = np.array([1, 2, 3, 4, 5, 6, 7, 8], dtype=complex)
N = len(x)

# ================================
# DFT (Manual)
# ================================
def DFT(x):
    N = len(x)
    X = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            X[k] += x[n] * np.exp(-2j * np.pi * k * n / N)
    return X

# ================================
# Radix-2 DIT FFT (Recursive)
# ================================
def FFT(x):
    N = len(x)
    
    if N <= 1:
        return x
    
    even = FFT(x[::2])
    odd = FFT(x[1::2])
    
    X = np.zeros(N, dtype=complex)
    
    for k in range(N//2):
        twiddle = np.exp(-2j * np.pi * k / N) * odd[k]
        X[k] = even[k] + twiddle
        X[k + N//2] = even[k] - twiddle
    
    return X

# ================================
# Compute outputs
# ================================
X_dft = DFT(x)
X_fft = FFT(x)

# ================================
# Display results
# ================================
print("Input x[n]:\n", x)

print("\nDFT Output:")
for i, val in enumerate(X_dft):
    print(f"X[{i}] = {val}")

print("\nFFT Output:")
for i, val in enumerate(X_fft):
    print(f"X[{i}] = {val}")

# ================================
# Compare difference
# ================================
print("\nDifference (DFT - FFT):")
print(np.round(X_dft - X_fft, 6))