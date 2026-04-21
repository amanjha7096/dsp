# AIM 1(a): Generate elementary signals using Python

import numpy as np
import matplotlib.pyplot as plt

# ================================
# 1. SINE WAVE
# ================================
f = 1
A = 2
samp_rate = 15
T_time = 3

time = np.arange(0, T_time, 1/(2*samp_rate))
sin_sig = A * np.sin(2*np.pi*f*time)

plt.figure(figsize=(12, 10))

plt.subplot(4,1,1)
plt.plot(time, sin_sig)
plt.title("Continuous Sine Wave")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)

plt.subplot(4,1,2)
plt.stem(time, sin_sig)
plt.title("Discrete Sine Wave")
plt.xlabel("n")
plt.ylabel("sin[n]")

# ================================
# 2. EXPONENTIAL SIGNAL
# ================================
decay = 0.5
exp_time = np.arange(-10, 10, 0.5)
exp_sig = np.exp(decay * exp_time)

plt.subplot(4,1,3)
plt.plot(exp_time, exp_sig)
plt.title("Continuous Exponential")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.grid(True)

plt.subplot(4,1,4)
plt.stem(exp_time, exp_sig)
plt.title("Discrete Exponential")
plt.xlabel("n")
plt.ylabel("e[n]")

# ================================
# 3. DISCRETE TIME AXIS
# ================================
n = np.arange(-10, 11)

# ================================
# 4. UNIT IMPULSE
# ================================
impulse = np.where(n == 0, 1, 0)

plt.figure(figsize=(12, 10))

plt.subplot(3,2,1)
plt.stem(n, impulse)
plt.title("Unit Impulse δ[n]")
plt.xlabel("n")
plt.ylabel("Amplitude")

# ================================
# 5. UNIT STEP
# ================================
t = np.arange(-10, 10, 0.1)

cont_step = np.where(t >= 0, 1, 0)
dis_step = np.where(n >= 0, 1, 0)

plt.subplot(3,2,2)
plt.plot(t, cont_step)
plt.title("Continuous Unit Step u(t)")
plt.xlabel("t")
plt.ylabel("Amplitude")

plt.subplot(3,2,3)
plt.stem(n, dis_step)
plt.title("Discrete Unit Step u[n]")
plt.xlabel("n")
plt.ylabel("Amplitude")

# ================================
# 6. RAMP SIGNAL
# ================================
cont_ramp = np.where(t >= 0, t, 0)
dis_ramp = np.where(n >= 0, n, 0)

plt.subplot(3,2,4)
plt.plot(t, cont_ramp)
plt.title("Continuous Ramp")
plt.xlabel("t")
plt.ylabel("Amplitude")

plt.subplot(3,2,5)
plt.stem(n, dis_ramp)
plt.title("Discrete Ramp")
plt.xlabel("n")
plt.ylabel("Amplitude")

# ================================
# SHOW ALL PLOTS
# ================================
plt.tight_layout()
plt.show()