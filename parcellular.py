import random

# Objective function
def fitness(x):
    return x ** 2

# Parameters
population_size = 12
cells = 3
iterations = 50
lower = -10
upper = 10

# Initialize population
population = [
    random.uniform(lower, upper)
    for _ in range(population_size)
]

# Divide population into cells
cell_size = population_size // cells

for t in range(iterations):

    new_population = []

    # Process each cell
    for c in range(cells):

        start = c * cell_size
        end = start + cell_size

        group = population[start:end]

        # Sort based on fitness
        group.sort(key=fitness)

        # Keep best individual
        new_group = [group[0]]

        while len(new_group) < cell_size:

            # Select parents
            p1, p2 = random.sample(group, 2)

            # Crossover
            child = (p1 + p2) / 2

            # Mutation
            if random.random() < 0.2:
                child += random.uniform(-1, 1)

            # Keep within limits
            child = max(lower, min(upper, child))

            new_group.append(child)

        new_population.extend(new_group)

    population = new_population

    # Exchange best individuals between cells
    best = min(population, key=fitness)

    for i in range(cells):
        population[i * cell_size] = best

# Display best solution
best = min(population, key=fitness)

print("Best Position:", best)
print("Best Fitness:", fitness(best))
