# k-Nearest Neighbour on the Iris Dataset

## Aim
Classify iris flowers into setosa, versicolor and virginica using k-NN.

## Dataset (`iris.csv`)
150 flowers, 4 features (sepal length/width, petal length/width in cm), 3 species with 50 each.

## Theory
k-NN is a **lazy learner**: it stores the training data and does no training.
To classify a new point:
1. Compute the **Euclidean distance** to every training point: d = √Σ(xᵢ − yᵢ)²
2. Take the **k closest** points
3. Predict the **majority class** among them

Small k is sensitive to noise; large k blurs class boundaries.

## How to run
```
pip install pandas scikit-learn matplotlib seaborn
python knn_iris.py
```

## Output
70/30 train/test split, k = 3: every test sample is printed as Correct/Wrong, plus accuracy and a classification report (`output.txt`). On this split all 45 test flowers are classified correctly.

![kNN](knn_iris.png)

Left: the dataset. Middle: confusion matrix. Right: test accuracy for k = 1…25.
