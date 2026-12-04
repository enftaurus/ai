import random
import matplotlib.pyplot as plt

N, POP, MAX_FIT = 8, 10, 28   # 28 = 8C2 = pairs of queens that do NOT attack
RESTART = 200                 # restart population if stuck this many generations

def fitness(ch):
    attacks = 0
    for i in range(N):
        for j in range(i + 1, N):
            if ch[i] == ch[j] or abs(ch[i] - ch[j]) == j - i:
                attacks += 1
    return MAX_FIT - attacks

def random_population():
    return [[random.randrange(N) for _ in range(N)] for _ in range(POP)]

def select(pop):
    # roulette wheel selection: fitter chromosomes are picked more often
    return random.choices(pop, weights=[fitness(c) for c in pop], k=2)

def crossover(a, b):
    c = random.randint(1, N - 1)
    return a[:c] + b[c:]

def mutate(ch):
    ch[random.randrange(N)] = random.randrange(N)
    return ch

def show(ch):
    print("Positions:", ch, " Fitness score:", fitness(ch))
    for r in range(N):
        print(" ".join("Q" if ch[r] == c else "." for c in range(N)))

text = input("Enter a population of 8 positions (e.g. 0 4 7 5 2 6 1 3) or press Enter: ").strip()
pop = random_population()
if text:
    pop[0] = [int(x) for x in text.replace(",", " ").replace("[", " ").replace("]", " ").split()]

print("\nInitial population of", POP)
for ch in pop:
    print(ch, "fitness =", fitness(ch))
print()

history, gen, best, stuck = [], 0, 0, 0
while True:
    pop.sort(key=fitness, reverse=True)
    f = fitness(pop[0])
    history.append(f)
    if gen % 200 == 0 or f == MAX_FIT:
        print(f"Generation {gen}: best {pop[0]} fitness = {f}")
    if f == MAX_FIT:
        break
    if f > best:
        best, stuck = f, 0
    else:
        stuck += 1
    if stuck == RESTART:
        print(f"Generation {gen}: stuck at {best}, generating a new population of {POP}")
        pop, best, stuck = random_population(), 0, 0
    pop = [pop[0]] + [mutate(crossover(*select(pop))) for _ in range(POP - 1)]
    gen += 1

print(f"\nSolution found in generation {gen}")
show(pop[0])

plt.figure(figsize=(9, 4))
plt.plot(history)
plt.axhline(MAX_FIT, color="red", linestyle="--", label="Goal (28)")
plt.xlabel("Generation")
plt.ylabel("Best fitness")
plt.title("Genetic Algorithm - 8 Queens (population 10)")
plt.legend()
plt.tight_layout()
plt.savefig("fitness_graph.png")
print("Graph saved as fitness_graph.png")
plt.show()
