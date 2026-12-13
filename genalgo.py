import random

# Fitness function
def fitness(chromosome):
    x = int(chromosome, 2)
    return x ** 2

# Create random chromosome
def create_chromosome(length):
    return ''.join(random.choice('01') for _ in range(length))

# Create initial population
def create_population(size, chromosome_length):
    return [create_chromosome(chromosome_length) for _ in range(size)]

# Selection
def select_parent(population):
    fitness_values = [fitness(individual) for individual in population]
    return random.choices(population,weights=fitness_values,k=1)[0]

# Crossover
def crossover(parent1, parent2):
    point = random.randint(1, len(parent1) - 1)
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    return child1, child2

# Mutation
def mutate(chromosome, mutation_rate):
    chromosome = list(chromosome)
    for i in range(len(chromosome)):
        if random.random() < mutation_rate:
            chromosome[i] = '1' if chromosome[i] == '0' else '0'
    return ''.join(chromosome)

# Genetic Algorithm
def genetic_algorithm(population_size=10,chromosome_length=5,mutation_rate=0.01,generations=50):
    population = create_population(population_size,chromosome_length)
    best = None
    for generation in range(generations):
        # Find best individual
        current_best = max(population, key=fitness)
        if best is None or fitness(current_best) > fitness(best):
            best = current_best
        new_population = []
        # Create next generation
        while len(new_population) < population_size:
            parent1 = select_parent(population)
            parent2 = select_parent(population)
            child1, child2 = crossover(parent1, parent2)
            child1 = mutate(child1, mutation_rate)
            child2 = mutate(child2, mutation_rate)
            new_population.append(child1)
            if len(new_population) < population_size:
                new_population.append(child2)
        population = new_population
    return best, int(best, 2), fitness(best)

best_chromosome, best_x, best_fitness = genetic_algorithm()
print("Best chromosome:", best_chromosome)
print("Best x:", best_x)
print("Best fitness:", best_fitness)
  
