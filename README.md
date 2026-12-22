# Reading logistic regression coefficients

**Question:** Do coefficient signs stay put when correlated features are in the model?

## Result

![result](figure.png)

| feature | mean_coef | same_sign_share |
|---|---|---|
| mean symmetry | 0.0309 | 0.51 |
| worst compactness | 0.0382 | 0.61 |
| concavity error | 0.0373 | 0.615 |
| mean smoothness | -0.1456 | 0.725 |
| smoothness error | -0.1454 | 0.725 |
| texture error | 0.2427 | 0.755 |
| concave points error | -0.3091 | 0.875 |
| mean fractal dimension | 0.2965 | 0.885 |
| symmetry error | 0.3185 | 0.92 |
| worst fractal dimension | -0.473 | 0.935 |
| mean compactness | 0.5139 | 0.94 |
| mean texture | -0.4723 | 0.975 |
| worst smoothness | -0.7428 | 0.985 |
| mean perimeter | -0.3831 | 0.985 |
| mean radius | -0.3922 | 0.99 |
| mean concave points | -0.977 | 1.0 |
| compactness error | 0.8338 | 1.0 |
| area error | -0.9915 | 1.0 |
| perimeter error | -0.739 | 1.0 |
| radius error | -1.305 | 1.0 |
| mean concavity | -0.8877 | 1.0 |
| mean area | -0.4549 | 1.0 |
| worst radius | -1.0193 | 1.0 |
| fractal dimension error | 0.7269 | 1.0 |
| worst area | -0.9757 | 1.0 |

Some coefficients keep their sign barely more often than a coin toss (mean symmetry: 51% of bootstraps).

## Run it

```bash
pip install -r requirements.txt
python -m unittest -v
python experiment.py
```

`notebook.ipynb` is the same thing as a self-contained Kaggle notebook. No downloads needed.

## Keep in mind

Regularisation strength changes coefficients. No statistical inference is attempted here.

This is a small teaching study. The numbers describe this setup only, and an explanation of a
model is not evidence that a feature causes anything.
