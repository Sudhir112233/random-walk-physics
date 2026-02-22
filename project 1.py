import random
import matplotlib.pyplot as plt

position = 0
positions = [position]

steps = 200

for i in range(steps):
    move = random.choice([-1, 1])
    position = position + move
    positions.append(position)

plt.plot(positions)
plt.xlabel("Step number")
plt.ylabel("Position")
plt.title("1D Random Walk Simulation")
plt.show()
