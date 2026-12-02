# Which Chicago food inspections fail?

**Notebook:** [food_inspections_logistic_regression.ipynb](food_inspections_logistic_regression.ipynb)
<!-- TODO after pushing: add an "Open in Colab" badge — the first cell uses wget, which works in Colab -->

## Question
Can the type, location and history of a restaurant inspection predict whether it fails?

## Data
- **Source:** City of Chicago, [Food Inspections](https://data.cityofchicago.org/Health-Human-Services/Food-Inspections/4ijn-s7e5) open data (downloaded 23 Nov 2026). The file is ~350 MB, so it is not stored here; the notebook's first cell downloads it.
- **One row:** one health inspection of a licensed food business on one date.
- **Size:** 226,404 inspections with a clear Pass or Fail result; 225,539 after dropping rows with no location or license, with 188 numeric features.

## Method
Logistic regression (scikit-learn), because the outcome is yes/no and the coefficients turn into odds ratios that are easy to explain. Features are standardized; the penalty strength C is compared at 0.01, 1 and 100.

## Main result
The model reaches 73.1% test accuracy, barely above the 72.9% you get by always predicting "Pass", and it catches only 8% of failures, so these features alone are weak predictors. The clearest effects: a complaint-driven inspection has about 2.2 times the odds of failing, and a re-inspection about 71% lower odds.

<!-- TODO: export one key plot to images/ and link it here: ![title](images/key_plot.png) -->

## What I learned
<!-- TODO: 1–2 sentences in your own words -->
