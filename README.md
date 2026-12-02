# Aizere Dauletbayeva — Data Science Portfolio

**Website:** https://moonicer.github.io/ds-portfolio/

I'm a Statistics and Data Science student at SDU University (Kazakhstan). I like turning messy real-world data into clear answers with regression and machine learning, and I'm working toward becoming an AI/ML engineer who understands how models work under the hood.

## Skills
- **Languages:** Python, R, SQL
- **Data:** pandas, NumPy, web scraping (requests, BeautifulSoup)
- **Statistics & ML:** linear and logistic regression, hypothesis testing, Bayesian modeling, scikit-learn, statsmodels, PyTorch, LightGBM
- **Visualization:** matplotlib, seaborn, Plotly, Power BI
- **Tools:** Jupyter, Google Colab, Git and GitHub

## Projects
| # | Project | What it answers | Tools |
|---|---------|-----------------|-------|
| ★ | [Loan default predictor](https://github.com/moonicer/loan-default-predictor-ml) | LightGBM model that estimates an applicant's default risk, deployed as an API on AWS that costs $0 while idle | Python, LightGBM, FastAPI, Docker, AWS, MLflow |
| 1 | [Which Chicago food inspections fail?](01-food-inspections-logistic-regression/) | Logistic regression on 225,000 city health inspections | Python, pandas, scikit-learn |
| 2 | [What drives diamond prices?](02-diamond-prices-linear-regression/) | Linear regression with diagnostics and dummy variables | Python, statsmodels, seaborn |
| 3 | [Bookworm: the Russian-language book market](03-bookworm-russian-book-market/) | Scraped 10,000 books, tested hypotheses, predicted genre from the description (team project) | Python, BeautifulSoup, scikit-learn, Power BI |
| 4 | [Power grid stability](04-grid-stability-multitask-network/) | A multi-task neural network predicts whether a grid becomes unstable, compared with LightGBM | Python, PyTorch, LightGBM |

### More projects
- [Kazakh localization QA tool](https://github.com/moonicer/machine_trans_suspect): Decentrathon 6.0 hackathon, team project
- All repositories: [github.com/moonicer](https://github.com/moonicer)

## Achievements and experience
- **BCC-HUB × MNU FinTech Hackathon** (Nov 2026): AI agent that checks software requirements
- **Femtech hackathon, Aldi** (Nov 2026): built the 3D exercises section of a postpartum support app
- **Decentrathon 6.0, Grand Mobile challenge** (Oct 2026): module that detects machine-translated Kazakh text
- **Udacity Data Analysis Fundamentals Nanodegree** (Jul 2025): [certificate](https://www.udacity.com/certificate/e/30041eac-4678-11f0-9a42-cfa2a423b72d)
- **Intern, Kyzylorda Hub Foundation** (Jun–Jul 2025): [certificate](https://drive.google.com/file/d/1hNdM_C0YCdoIdoPcw9cM8SaatAEPmncE/view)
- **Product Bee × Tech Orda, 26-week program** (Mar 2025): [certificate](https://drive.google.com/file/d/1_8I0TuS09DAGsdVMvkeh4M89UCwSTCQB/view)
- **HackerRank** skill certificate: [certificate](https://www.hackerrank.com/certificates/iframe/518201f59ef2)

## Contact
- GitHub: [moonicer](https://github.com/moonicer)
- LinkedIn: [aizere-d](https://www.linkedin.com/in/aizere-d-8bb7ba32a)
- Email: aizere1019@gmail.com

## Adding a new project
Every project page on the website is generated from one small text file in `site/content/projects/`.

1. Create the project from the template (run in the repo folder):
   ```
   python tools/new_project.py "Can we predict X from Y?"
   ```
   This makes a project folder (`NN-slug/` with `README.md`, `images/`, `data/`), its website file `site/content/projects/NN-slug.toml`, and a row in the table above.
2. Put your notebook in the new folder and make it save its key plot to `images/key_plot.png`.
3. Fill in every `TODO` in the `.toml` file and the folder's `README.md`. Unfilled TODOs show as red boxes on the site.
4. Preview locally with `python site/build.py .` and open `index.html`, or just push: the GitHub Action runs every notebook, rebuilds the site and publishes it.

Experience, certificates and the skills table live in `site/content/about.toml`.
