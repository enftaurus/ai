# Decision Tree Classifier: Salaries Dataset

## Aim
Build a Decision Tree classifier that predicts whether an employee earns more than $100k from company, job and degree.

## Dataset (`salaries.csv`, 16 rows)
| column | values |
|---|---|
| company | google, abc pharma, facebook |
| job | sales executive, business manager, computer programmer |
| degree | bachelors, masters |
| salary_more_then_100k | 0 / 1 (target) |

## Theory
A decision tree splits the data on the attribute that gives the purest child nodes.
- **Entropy** H(S) = −Σ pᵢ log₂ pᵢ
- **Information gain** = H(parent) − weighted average H(children)
- The attribute with the highest gain becomes the split; repeat until leaves are pure

Text categories are converted to numbers with `LabelEncoder` before training.

## How to run
```
pip install pandas scikit-learn matplotlib seaborn
python decision_tree_salaries.py
```

## Output
```
Accuracy on dataset: 1.0
['google', 'computer programmer', 'bachelors'] -> salary > 100k: No
['google', 'computer programmer', 'masters'] -> salary > 100k: Yes
['abc pharma', 'sales executive', 'masters'] -> salary > 100k: No
```

![Decision tree](decision_tree.png)

Left: the learned tree. Middle: salary class count per company. Right: confusion matrix.
