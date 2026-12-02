# What drives diamond prices?

**Notebook:** [diamond_prices_linear_regression.ipynb](diamond_prices_linear_regression.ipynb)

## Question
How much do carat weight, clarity and color each add to a diamond's price, and does a linear model describe the price well?

## Data
- **Source:** a simulated dataset generated inside the notebook (random seed 42). Because the true price formula is known, the estimated effects can be checked against the truth.
- **One row:** one diamond.
- **Size:** 200 rows, 4 variables: carat weight, clarity score (1 = worst, 10 = best), color grade (D, E, F, G; D is the best), and price in US dollars. Ten carat values were deliberately removed and filled with the mean.

## Method
Multiple linear regression by ordinary least squares (statsmodels, checked against scikit-learn). Fit is measured with R², RMSE and MAE. The residuals-vs-fitted plot and a Q-Q plot check whether the model's assumptions (constant spread, normal errors) hold. Color is added as dummy variables with D as the reference grade.

## Main result
Carat weight and clarity alone explain **84% of the variation in price** (R² = 0.837, typical error about $720). Each extra carat adds about **$3,970** and each clarity point about **$340**, close to the true values of $4,000 and $350. Adding color raises R² to 0.876; grades F and G are about $690–$800 cheaper than D. The residuals scatter evenly around zero with no pattern, so a straight-line model fits well; the Q-Q plot shows they are close to normal apart from a few unusually cheap diamonds in the left tail.

![Residual diagnostics](images/key_plot_residuals.png)

## What I learned
The most useful new idea for me was the dummy variable trap: if all four color categories get a column alongside the intercept, the columns add up to the intercept, the model cannot separate their effects, and one category has to be dropped as the reference.
