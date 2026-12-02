# Which Chicago food inspections fail?

**Notebook:** [food_inspections_logistic_regression.ipynb](food_inspections_logistic_regression.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/moonicer/ds-portfolio/blob/main/01-food-inspections-logistic-regression/food_inspections_logistic_regression.ipynb)

## Question
Can the type of an inspection, the restaurant's location and its inspection history predict whether a Chicago food inspection fails?

## Data
- **Source:** City of Chicago open data, [Food Inspections](https://data.cityofchicago.org/Health-Human-Services/Food-Inspections/4ijn-s7e5), downloaded 23 November 2026. The file is about 350 MB, so it is not stored in this repository; the notebook's first cell downloads it (run it in Google Colab).
- **One row:** one health inspection of a licensed food business on one date.
- **Size:** 226,404 inspections with a clear Pass or Fail result (72.9% pass, 27.1% fail). After dropping 865 rows with no location or license number: 225,539 rows and 188 numeric features (coordinates, month, number of earlier inspections and 184 yes/no indicator columns for inspection type, facility type and ZIP code).

## Method
Logistic regression (scikit-learn). The outcome is yes/no, and the coefficients convert into odds ratios that are easy to explain to a non-statistician. Features are standardized so the coefficients are comparable. I first fit a two-feature model to interpret odds ratios, then the full model, and then compared three penalty strengths (C = 0.01, 1 and 100).

## Main result
The full model is right 73.1% of the time on new inspections, only slightly better than the 72.9% you would get by always guessing "Pass", and it catches just 8% of real failures. Inspection records alone are weak predictors of failure. The clearest signal is the reason for the visit: an inspection triggered by a complaint has about **2.2 times the odds** of failing, and a re-inspection has about **71% lower odds**.

![Confusion matrix](images/key_plot_confusion_matrix.png)

## What I learned
Because only about a quarter of inspections fail, accuracy could hardly rise above the "always pass" baseline: class imbalance hides how badly the model finds the rare class. Next I would give the failure class more weight (class weights, or `pos_weight` in a neural network) so the model is pushed to catch more failures.
