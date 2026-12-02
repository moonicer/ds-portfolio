# What drives diamond prices?

**Notebook:** [diamond_prices_linear_regression.ipynb](diamond_prices_linear_regression.ipynb)

## Question
How much do carat weight, clarity and color each add to a diamond's price?

## Data
- **Source:** a simulated dataset generated in the notebook (random seed 42), so the true effects are known and the model can be checked against them.
- **One row:** one diamond.
- **Size:** 200 rows, 4 variables (Carats, Clarity 1–10, Color D–G, Price in USD); 10 missing carat values are filled with the mean.

## Method
Ordinary least squares linear regression (statsmodels), with residual diagnostics and a dummy-coded color variable.
<!-- TODO: check this matches the notebook after re-running -->

## Main result
<!-- TODO after re-running: 2–3 sentences with the R² and the key coefficients, plus one plot -->

## What I learned
<!-- TODO -->
