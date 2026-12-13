import random

# Target function
def target(x):
    return x**2 + 2*x + 1

# Available functions and terminals
functions = ['+', '-', '*']
terminals = ['x', '1', '2']

# Generate random expression
def generate():
    a = random.choice(terminals)
    op = random.choice(functions)
    b = random.choice(terminals)
    return (a, op, b)

# Evaluate expression
def evaluate(expr, x):
    a, op, b = expr

    a = x if a == 'x' else int(a)
    b = x if b == 'x' else int(b)

    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    else:
        return a * b

# Fitness calculation
def fitness(expr):
    error = 0

    for x in range(-3, 4):
        error += abs(target(x) - evaluate(expr, x))

    return error

# Initialize population
population = [generate() for _ in range(20)]

# GEP process
for generation in range(50):

    population.sort(key=fitness)

    best = population[0]

    new_population = [best]

    while len(new_population) < 20:

        parent = random.choice(population[:10])

        child = list(parent)

        # Mutation
        index = random.randint(0, 2)

        if index == 1:
            child[index] = random.choice(functions)
        else:
            child[index] = random.choice(terminals)

        new_population.append(tuple(child))

    population = new_population

# Display best expression
best = min(population, key=fitness)

print("Best Expression:", best)
print("Fitness:", fitness(best))
