# AI / ML Lab Programs

All 12 lab sets, each with two programs. Every question folder is self-contained: the code, any dataset it needs, `theory.md` (aim, theory, algorithm, how to run), `output.txt`, and graphs for the ML programs.

## Setup
```
pip install -r requirements.txt
```
Run any program from inside its folder, e.g.
```
cd SET-06/Q2_knn_iris
python knn_iris.py
```

## Sets

| Set | Q1 | Q2 |
|---|---|---|
| SET-01 | [Missionaries & Cannibals (BFS)](SET-01/Q1_missionaries_cannibals_bfs) | [BFS path start → goal](SET-01/Q2_bfs_path) |
| SET-02 | [Alpha-Beta Pruning](SET-02/Q1_alpha_beta_pruning) | [Perceptron AND gate + network](SET-02/Q2_perceptron_and_gate) |
| SET-03 | [Perceptron AND gate + network](SET-03/Q1_perceptron_and_gate) | [8 Queens (Backtracking)](SET-03/Q2_8_queens_backtracking) |
| SET-04 | [Decision Tree, salaries dataset](SET-04/Q1_decision_tree_salaries) | [8-Puzzle optimal moves (A*)](SET-04/Q2_8_puzzle_optimal_moves) |
| SET-05 | [IDDFS depth + path](SET-05/Q1_iddfs_depth_path) | [Multi-Layer Feed Forward NN](SET-05/Q2_mlffnn) |
| SET-06 | [Water Jug (4L, 3L → 2L)](SET-06/Q1_water_jug) | [k-NN, iris dataset](SET-06/Q2_knn_iris) |
| SET-07 | [Genetic Algorithm 8 Queens](SET-07/Q1_genetic_algorithm_8_queens) | [k-Means, iris dataset](SET-07/Q2_kmeans_iris) |
| SET-08 | [Locally Weighted Regression](SET-08/Q1_locally_weighted_regression) | [Perceptron OR gate + network](SET-08/Q2_perceptron_or_gate) |
| SET-09 | [Generative AI chatbot (Gemini)](SET-09/Q1_generative_ai_chatbot) | [Perceptron OR gate + network](SET-09/Q2_perceptron_or_gate) |
| SET-10 | [Tic-Tac-Toe, human vs AI (Minimax)](SET-10/Q1_tic_tac_toe_minimax_human_vs_ai) | [Backpropagation error + weight update](SET-10/Q2_backpropagation) |
| SET-11 | [DFS path start → goal](SET-11/Q1_dfs_path) | [CNN cat vs dog (PyTorch)](SET-11/Q2_cnn_cat_vs_dog) |
| SET-12 | [FIND-S, EnjoySport](SET-12/Q1_find_s_enjoysport) | [8-Puzzle BFS](SET-12/Q2_8_puzzle_bfs) |

## Datasets
Copies of every dataset are also in [`datasets/`](datasets):

| File | Used in | Description |
|---|---|---|
| `enjoysport.csv` | SET-12 Q1 | Mitchell's EnjoySport (4 examples) |
| `salaries.csv` | SET-04 Q1 | company / job / degree → salary > 100k (16 rows) |
| `iris.csv` | SET-06 Q2, SET-07 Q2 | Fisher's iris (150 flowers, 3 species) |
| `tips.csv` | SET-08 Q1 | Restaurant tips (244 rows) |

The CNN (SET-11 Q2) downloads the Oxford-IIIT Pet dataset with torchvision on first run.

## Notes
- **SET-09 Q1** needs a free Gemini API key in `GEMINI_API_KEY` (see its theory.md).
- **SET-10 Q1** and **SET-07 Q1** are interactive (they ask for input).
- Repeated questions (Perceptron AND in SET-02/03, Perceptron OR in SET-08/09) are copied so each set stands alone.
