# Genetic Algorithm

## What it is
A search/optimization technique inspired by natural selection. A population of candidate solutions evolves over generations until it reaches the goal.

## Key terms
- **Chromosome**: one candidate solution (here, a string)
- **Fitness function**: how good a candidate is (here, number of characters matching `HELLO WORLD`)
- **Selection**: keep the fittest half as parents
- **Crossover**: join two parents at a random cut point to make a child
- **Mutation**: randomly change a gene with small probability (1%) to keep diversity
- **Elitism**: top 10 are copied unchanged to the next generation

## Algorithm
1. Generate a random population
2. Evaluate fitness of each individual
3. Stop if the best equals the target
4. Select parents, apply crossover + mutation to form the new population
5. Repeat from step 2

## How to run
```
pip install matplotlib
python genetic_algorithm.py
```

## Output
Prints the best string each generation until `HELLO WORLD` is found, and saves `fitness_graph.png` (best fitness vs generation). Generation count varies per run since it is random.

![Fitness graph](fitness_graph.png)
