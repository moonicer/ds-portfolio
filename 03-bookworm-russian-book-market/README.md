# Bookworm: what does the Russian-language book market look like?

**Team project** (April 2026) with Tomiris Bakyt, Tomiris Yerzatkhan and Lailya Mukhambetova.
**My part:** the web scraper and the machine learning models.

**Notebook:** [bookworm_analysis.ipynb](bookworm_analysis.ipynb) · [Report (PDF)](bookworm_report.pdf) · [Slides (PDF)](bookworm_presentation.pdf) · Power BI dashboard: [bookworm_dashboard.pbix](bookworm_dashboard.pbix)

## Question
What patterns exist in a large online Russian-language library: which genres dominate, how book length differs by genre and over time, and can a book's genre be predicted from its description?

## Data
- **Source:** scraped from the online book sites [loveread.ec](https://loveread.ec) and [flip.kz](https://www.flip.kz) with Python (requests and BeautifulSoup), with pauses between requests to avoid loading the servers. Saved as [data/bookworm_dataset.csv](data/bookworm_dataset.csv).
- **One row:** one book.
- **Size:** 10,194 books and 11 variables (title, genre, description, author, publisher, year, ISBN, pages, print run, format, language). Print run and format were missing for over 95% of books and were dropped.

## Method
1. **Cleaning:** fixed garbled Cyrillic text and text-encoded numbers (years and page counts); most books had several genres, so only the first listed genre was kept, filled missing years with the author's median year, removed duplicates.
2. **Feature engineering:** book age, description length, book size group, author's number of books, a crime-keyword flag.
3. **Statistics:** t-tests, chi-square tests, ANOVA and proportion tests, for example whether genres differ in length and whether the genre mix differs between publishers.
4. **Prediction:** a genre classifier for the 4 largest genre groups (4,342 books). Text descriptions were turned into word-importance scores (TF-IDF) and combined with numeric features. Logistic regression was the simple baseline, compared with a small neural network (multilayer perceptron), both tuned with cross-validation.

## Main result
Fantasy and detective fiction dominate the catalogue, and fantasy books are significantly longer than women's detective novels (ANOVA, p = 0.002). A book's genre can be predicted from its description quite well: logistic regression is correct **85%** of the time and the neural network **88%**, with fantasy easiest to recognize (94%) and romance hardest (80%).

![Confusion matrix of the neural network](images/key_plot_confusion_matrix.png)

## What I learned
Cyrillic text was the main trap: the scraper had to handle encoding problems before any analysis could start. Predicting genre was hard because most books belong to several genres and I kept only the first one. Tuning the neural network (the number of neurons in its layers) changed results more than switching to a different type of model.
