# Locally Weighted Regression (LWR)

## Aim
Implement Locally Weighted Regression and fit it to data points.

## Dataset (`tips.csv`)
The standard restaurant **tips** dataset (244 rows). x = `total_bill`, y = `tip`.

## Theory
Ordinary linear regression fits one straight line to all the data. LWR fits a **separate weighted line for every query point x₀**, giving nearby points more importance.
- Gaussian weight: wᵢ = exp(−(xᵢ − x₀)² / 2τ²)
- Weighted least squares: θ = (XᵀWX)⁻¹ XᵀWy
- Prediction: ŷ = x₀ · θ

It is **non-parametric**: it keeps the training data and solves a fresh fit for every prediction.
The bandwidth **τ (tau)** controls smoothness: small τ follows the data closely (risk of overfitting); large τ becomes almost a straight line.

## How to run
```
pip install numpy pandas matplotlib seaborn
python locally_weighted_regression.py
```

## Output
```
total_bill = 10 -> predicted tip = 1.87
total_bill = 20 -> predicted tip = 3.13
total_bill = 30 -> predicted tip = 3.98
```

![LWR](lwr.png)

Curves for τ = 1 (wiggly), 5 and 20 (nearly linear).
