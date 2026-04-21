import numpy as np
import matplotlib.pyplot as plt

# ================================
# Define range
# ================================
n = np.arange(-5, 15)

# Unit step
def u(n):
    return np.where(n >= 0, 1, 0)

# Delta
def delta(n):
    return np.where(n == 0, 1, 0)

# ================================
# Define signals
# ================================
# x(n)=2δ(n)+δ(n-1)-δ(n-3)+δ(n+2)
x = 2*delta(n) + delta(n-1) - delta(n-3) + delta(n+2)

# h(n)=0.5^n u(n) - 0.5^(n-3) u(n-3)
h = (0.5)**n * u(n) - (0.5)**(n-3) * u(n-3)

# Rename (your style)
a = x
b = h

# ================================
# Matrix Method (your approach)
# ================================
matrix = np.zeros((len(b), len(a)))

for i in range(len(b)):
    for j in range(len(a)):
        matrix[i, j] = b[i] * a[j]

print("Matrix:\n", matrix)

# ================================
# Convolution from matrix
# ================================
n_out = len(a) + len(b) - 1
c = np.zeros(n_out)

for i in range(len(a)):
    for j in range(len(b)):
        c[i + j] += matrix[j, i]

print("\nManual Convolution Output:\n", c)

# ================================
# NumPy Convolution
# ================================
y_np = np.convolve(a, b)

print("\nNumPy Convolution Output:\n", y_np)

# ================================
# Output index
# ================================
n_conv = np.arange(n[0] + n[0], n[-1] + n[-1] + 1)

# ================================
# Plotting
# ================================
plt.figure(figsize=(12,10))

plt.subplot(4,1,1)
plt.stem(n, x)
plt.title("Input x(n)")
plt.grid()

plt.subplot(4,1,2)
plt.stem(n, h)
plt.title("Impulse Response h(n)")
plt.grid()

plt.subplot(4,1,3)
plt.stem(n_conv, c)
plt.title("Output (Matrix Method)")
plt.grid()

plt.subplot(4,1,4)
plt.stem(n_conv, y_np)
plt.title("Output (NumPy Convolution)")
plt.grid()

plt.tight_layout()
plt.show()