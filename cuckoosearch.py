
Open In Colab


import random
import math

# Fitness function
def fitness(x):
    return x ** 2

# Parameters
n = 10
iterations = 50
pa = 0.25
alpha = 0.5

# Initialize nests
nests = [random.uniform(-10, 10) for _ in range(n)]

best = max(nests, key=fitness)

# Cuckoo Search
for _ in range(iterations):

    for i in range(n):

        # Generate new solution using Levy flight
        step = random.gauss(0, 1)
        new = nests[i] + alpha * step

        new = max(-10, min(10, new))

        # Select a random nest
        j = random.randrange(n)

        # Replace nest if new solution is better
        if fitness(new) > fitness(nests[j]):
            nests[j] = new

    # Abandon worst nests
    for i in range(n):
        if random.random() < pa:
            nests[i] = random.uniform(-10, 10)

    # Update best solution
    current = max(nests, key=fitness)

    if fitness(current) > fitness(best):
        best = current

# Display result
print("Best Solution:", best)
print("Maximum Fitness:", fitness(best))
