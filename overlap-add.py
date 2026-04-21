import numpy as np

def c_conv(xn, hn):
    N = len(xn)
    y = np.zeros(N)

    for n in range(N):
        for i in range(N):
            y[n] += xn[i] * hn[(n - i) % N]
    return y


# ================================
# main program
# ================================
xn = np.array([3,-1,0,1,3,2,0,1,2,1])
hn = np.array([1,1,1])

N = len(xn)
M = len(hn)

L = 5   # block size

# total output
y1 = np.zeros(N + M - 1)

# number of blocks
num_blocks = int(np.ceil(N / L))

for i in range(num_blocks):

    start = i * L
    end = min(start + L, N)

    x_block = xn[start:end]

    # pad block to length L
    if len(x_block) < L:
        x_block = np.pad(x_block, (0, L - len(x_block)))

    # pad for convolution (L + M -1)
    x_block = np.pad(x_block, (0, M - 1))

    # pad h to same size
    h_pad = np.pad(hn, (0, len(x_block) - M))

    print("x_block:", x_block)

    y_block = c_conv(x_block, h_pad)

    print("y_block:", y_block)

    # overlap-add
    y1[start:start + len(y_block)] += y_block
    print()

print("Final Output:", y1)