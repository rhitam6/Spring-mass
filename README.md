A Python tool to simulate how a mass on a spring vibrates, and how mass and damping change the motion. Built with NumPy and Matplotlib.

*Problem*

A mass attached to a spring, pulled from its natural position and released, oscillates back and forth. Two questions:
1.  How fast does it bounce, and how does the mass change that?
2.  How does damping make the bounces die down over time?

*Theory*

The spring pulls back with Hooke's law:              F = -k * x
(where k is the spring stiffness (N/m) and x is the displacement. The minus sign means the force always acts opposite to the displacement, pulling the mass back)
For a mass m pulled to x0 and released from rest, the displacement over time is:
x(t) = x0 * cos(w*t),   w = sqrt(k/m)     (w = omega)
{omega(w) is the natural frequency in rad/s.
Frequency in Hz: f = w / (2 * pi)
Time for one full bounce (period): T = 1 / f }
Displacement (with damping involved) :           x(t) = x0 * exp(-zeta * w * t) * cos(w * t)
{where zeta is the damping ratio. zeta = 0 means no damping (bounces never die); larger zeta means the motion dies down faster.}

*What the program does*

The user enters mass, spring stiffness, and initial displacement. It produces two graphs:
1.  Effect of damping (diff zeta.png) — undamped motion compared with damping ratios 0.05, 0.1 and 0.3.
2.  Effect of mass (mass change.png) — the entered mass compared with 2x and 0.5x that mass, same spring.
Example run
Inputs: m = 1 kg, k = 100 N/m, x0 = 0.1 m
•  Natural frequency: 1.59 Hz
•  Time for one bounce: 0.63 s
•  Peak displacement stays at +-0.1 m without damping, matching the initial pull.
Key observations
•  Heavier mass bounces slower. With the same spring, quadrupling the mass halves w(from 10 to 5 rad/s in the example), so each bounce takes twice as long. The restoring force does not increase with mass; the acceleration a = F / m decreases.
•  Stiffer spring bounces faster, because a larger k gives a stronger restoring force for the same stretch.
•  Damping shrinks the peaks each bounce until the mass settles.

*How to run*

pip install numpy matplotlib
python mass_sping.py
Enter mass (kg), spring stiffness (N/m), and initial displacement (m) when prompted. The two graph will be plotted.
What I learned
•  How Hooke's law and inertia together produce vibration, and where w = sqrt(k / m) comes from.
•  Predicting a graph before running the code, then verifying: heavier mass stretched the curve sideways exactly as predicted.
•  How a damping envelope exp(-zeta * omega * t) turns an ideal never-ending oscillation into realistic decaying motion.
•  Comparing cases on one graph with label= and plt.legend(), and saving figures with plt.savefig().
