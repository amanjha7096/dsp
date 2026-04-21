import numpy as np

def circular_conv(x, h):
    N = len(x)
    y = np.zeros(N)

    for n in range(N):
        for k in range(N):
            y[n] += x[k] * h[(n - k) % N]
    return y

# ================================
# Input
# ================================
h = np.array([1, 1, 1])
x = np.array([3, -1, 0, 1, 3, 2, 0, 1, 2, 1])

M = len(h)
L = int(input("Enter L (>M): "))   # e.g. 4
N = L + M - 1

# Pad h to length N
h = np.pad(h, (0, N - M))

# Pad x (initial M-1 zeros)
x = np.pad(x, (M-1, 0))

# Output
y_final = []

# ================================
# Processing blocks
# ================================
for i in range(0, len(x) - (M-1), L):
    block = x[i:i+N]

    if len(block) < N:
        block = np.pad(block, (0, N - len(block)))

    print(f"Block: {block}")

    y = circular_conv(block, h)

    # discard first M-1 samples
    y_valid = y[M-1:]

    print(f"Output block: {y_valid}")

    y_final.extend(y_valid)

print("\nFinal Output:", y_final)