import random

# Objective function
def fitness(x):
    return x ** 2

# Parameters
wolves = 5
iterations = 50
lower = -10
upper = 10

# Initialize wolf positions
positions = [random.uniform(lower, upper) for _ in range(wolves)]

# GWO
for t in range(iterations):

    # Sort wolves based on fitness
    positions.sort(key=fitness)

    alpha = positions[0]
    beta = positions[1]
    delta = positions[2]

    # Decrease a from 2 to 0
    a = 2 - (2 * t / iterations)

    for i in range(wolves):
        x = positions[i]

        # Update position using three leaders
        new_positions = []

        for leader in [alpha, beta, delta]:

            r1 = random.random()
            r2 = random.random()

            A = 2 * a * r1 - a
            C = 2 * r2

            D = abs(C * leader - x)

            new_x = leader - A * D

            new_positions.append(new_x)

        # Average the three positions
        positions[i] = sum(new_positions) / 3

        # Keep position within limits
        positions[i] = max(lower, min(upper, positions[i]))

# Find best wolf
best = min(positions, key=fitness)

print("Best Position:", best)
print("Best Fitness:", fitness(best))
