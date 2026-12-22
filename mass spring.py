import numpy as np
import matplotlib.pyplot as plt

m = float(input("Mass (kg): "))
k = float(input("Spring const k (N/m): "))
x0 = float(input("Initial Displacement (m): "))

omega = np.sqrt(k/m)
freq = omega / (2 * np.pi)       # w = 2pi/T   => 1/T = freq = w/2pi
period = 1/freq
zeta = 0.1

t = np.linspace(0, 2, 1000)

# Undamped vs Damped graph
x_undamped = x0 * np.cos(omega * t)
plt.figure()
plt.plot(t, x_undamped, label = "Undamped")
for zeta in [0.5, 0.1, 0.3] :
    x = x0 * np.exp(-zeta * omega * t) * np.cos(omega * t)
    plt.plot(t, x, label = f"Damping zeta = {zeta}")
plt.xlabel("Time (s)")
plt.ylabel("Displacement (m)")
plt.title("Effect of damping on Spring Mass system")
plt.grid(True)
plt.legend()



# Effect of Mass
plt.figure()
for mass in [m, 2*m, m/2] :
    w = np.sqrt(k/mass)
    plt.plot(t, x0*np.cos(w*t), label = f"m = {mass} kg")
plt.xlabel("Time (s)")
plt.ylabel("Displacement (m)")
plt.title("Heavier mass bounce slower")
plt.grid(True)
plt.legend()



plt.show()