import numpy as np
import matplotlib.pyplot as plt

# Define unit step function
def u(n):
    return np.where(n >= 0, 1, 0)

# Define range of n
n = np.arange(-10, 15)

# Given signal x[n] = 2u(n) + 3u(n-3) - 5u(n-7)
x = 2*u(n) + 3*u(n-3) - 5*u(n-7)

# Choose shift value
k = 2

# -------------------------------
# Case 1: Shift then Flip
# x[n-k] → x[-n+k]
x_shift = 2*u(n-k) + 3*u(n-k-3) - 5*u(n-k-7)
x_shift_flip = np.flip(x_shift)

# -------------------------------
# Case 2: Flip then Shift
# x[-n] → x[-n-k]
n_flip = -n
x_flip = 2*u(n_flip) + 3*u(n_flip-3) - 5*u(n_flip-7)

# Shift after flipping
n_flip_shift = n + k
x_flip_shift = 2*u(-n_flip_shift) + 3*u(-n_flip_shift-3) - 5*u(-n_flip_shift-7)

# -------------------------------
# Plotting
plt.figure(figsize=(12, 8))

plt.subplot(3,1,1)
plt.stem(n, x, basefmt=" ")
plt.title("Original Signal x[n]")
plt.grid()

plt.subplot(3,1,2)
plt.stem(n, x_shift_flip, basefmt=" ")
plt.title("Shift then Flip: x[-n + k]")
plt.grid()

plt.subplot(3,1,3)
plt.stem(n, x_flip_shift, basefmt=" ")
plt.title("Flip then Shift: x[-n - k]")
plt.grid()

plt.tight_layout()
plt.show()