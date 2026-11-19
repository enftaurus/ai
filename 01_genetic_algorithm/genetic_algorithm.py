import random
import matplotlib.pyplot as plt

TARGET = "HELLO WORLD"
GENES = "ABCDEFGHIJKLMNOPQRSTUVWXYZ "
POP, MUT = 100, 0.01

def fitness(s):
    return sum(a == b for a, b in zip(s, TARGET))

def crossover(a, b):
    c = random.randint(1, len(TARGET) - 1)
    return a[:c] + b[c:]

def mutate(s):
    return "".join(random.choice(GENES) if random.random() < MUT else ch for ch in s)

pop = ["".join(random.choice(GENES) for _ in TARGET) for _ in range(POP)]
best, gen = [], 0
while True:
    pop.sort(key=fitness, reverse=True)
    best.append(fitness(pop[0]))
    print(f"Gen {gen}: {pop[0]} fitness={best[-1]}")
    if pop[0] == TARGET:
        break
    parents = pop[:POP // 2]
    pop = parents[:10] + [mutate(crossover(*random.sample(parents, 2))) for _ in range(POP - 10)]
    gen += 1

plt.plot(best)
plt.xlabel("Generation")
plt.ylabel("Best Fitness")
plt.title("Genetic Algorithm Progress")
plt.savefig("fitness_graph.png")
print("Graph saved as fitness_graph.png")
