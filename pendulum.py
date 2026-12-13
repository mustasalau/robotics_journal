import math
import matplotlib.pyplot as plt

g = 9.8      # gravity, m/s^2
l = .5    # pendulum length, m
dt = 0.02    # time step, s

theta = 0.03  # angle from upright, radians
omega = 0.0   # angular velocity, rad/s
step = 0
times = [0.0]
angles = [math.degrees(theta)]

while abs(math.degrees(theta)) <= 12:
    omega += (g / l) * theta * dt
    theta += omega * dt  # uses the omega just updated
    step += 1
    times.append(step * dt)
    angles.append(math.degrees(theta))
    print("step {}: theta = {:.3f} deg".format(step, math.degrees(theta)))

plt.plot(times, angles, marker=".")
plt.axhline(12, color="red", linestyle="--", label="12 deg limit")
plt.xlabel("time (s)")
plt.ylabel("theta (deg)")
plt.title("Inverted pendulum angle, l = {} m".format(l))
plt.grid(True)
plt.legend()
plt.savefig("pendulum.png", dpi=150)
plt.show()
