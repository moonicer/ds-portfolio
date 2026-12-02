"""Run from the repo root: python site/build.py .
Builds the portfolio site (index.html + site/*.html) from the PROJECTS list below."""
import html, math, random, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
GH = "https://github.com/moonicer/ds-portfolio/blob/main"
E = html.escape

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800'
         '&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;0,6..72,700;1,6..72,400'
         '&family=UnifrakturMaguntia&display=swap" rel="stylesheet">')

PROJECTS = [
  dict(slug="loan-default", letter="A", feature=True,
    title="Will this borrower default?",
    short="Loan default risk, from model to live API",
    dek="A LightGBM model that estimates the chance a loan applicant will not repay, packaged as an API that costs nothing while nobody is using it.",
    tags=["LightGBM", "FastAPI", "Docker", "AWS Fargate", "MLflow", "GitHub Actions"],
    year="2026", team=None,
    img="https://img.youtube.com/vi/DINwGvtjVeQ/maxresdefault.jpg", img_remote=True,
    img_alt="Screenshot from the system demo video",
    links=[("Code on GitHub", "https://github.com/moonicer/loan-default-predictor-ml"),
           ("EDA notebook", "https://github.com/moonicer/loan-default-predictor-ml/blob/main/notebooks/eda.ipynb"),
           ("Demo video", "https://www.youtube.com/watch?v=DINwGvtjVeQ"),
           ("Data: Kaggle", "https://www.kaggle.com/datasets/nikhil1e9/loan-default")],
    question="Given an applicant's age, income, employment, credit score and the loan they ask for, how likely are they to default? And can that answer be delivered in a fraction of a second without paying for a server that sits idle?",
    data=[("Source", '<a href="https://www.kaggle.com/datasets/nikhil1e9/loan-default">Loan Default Prediction Dataset</a> on Kaggle.'),
          ("One row", "One loan application with its known outcome (repaid or defaulted)."),
          ("Size", "Over 50,000 applications and 15 engineered features: demographic, financial and behavioural, such as age, annual income, employment status, loan amount and credit score.")],
    method="""<p>A <b>LightGBM</b> gradient-boosted tree classifier, a strong standard choice for tables of mixed numeric and categorical data. Experiments and model versions are tracked in MLflow.</p>
<p>The model is served by a <b>FastAPI</b> endpoint with a Gradio interface, packaged in Docker and run on <b>AWS ECS Fargate</b>. The service scales down to zero tasks when idle, so it costs nothing until someone sends a request. GitHub Actions builds and deploys every change.</p>""",
    result="""<p>On held-out applications the model reports <b>94.2% accuracy</b>, a <b>ROC-AUC of 0.91</b> and a precision of 0.87 for the default class: when it flags a borrower as risky, it is right 87% of the time. Each prediction takes under 50 milliseconds, and the system costs $0 per month while idle.</p>""",
    learned="Training the model was only half the work. Packaging it in Docker, deploying it on AWS and making it scale to zero taught me what it takes to turn a notebook into a service that other people can actually use, at almost no cost."),

  dict(slug="food-inspections", letter="B",
    title="Which Chicago food inspections fail?",
    short="Logistic regression on 225,000 health inspections",
    dek="Logistic regression on 225,000 city health inspections, and why 73% accuracy was not the good news it sounds like.",
    tags=["Python", "pandas", "scikit-learn", "Logistic regression"], year="2026", team=None,
    img="01-food-inspections-logistic-regression/images/key_plot_confusion_matrix.png",
    img_alt="Confusion matrix of the logistic regression on test inspections",
    links=[("Notebook", f"{GH}/01-food-inspections-logistic-regression/food_inspections_logistic_regression.ipynb"),
           ("Open in Colab", "https://colab.research.google.com/github/moonicer/ds-portfolio/blob/main/01-food-inspections-logistic-regression/food_inspections_logistic_regression.ipynb"),
           ("Data: City of Chicago", "https://data.cityofchicago.org/Health-Human-Services/Food-Inspections/4ijn-s7e5")],
    question="Can the reason for an inspection, the restaurant's location and its inspection history predict whether a Chicago food inspection fails?",
    data=[("Source", 'City of Chicago open data, <a href="https://data.cityofchicago.org/Health-Human-Services/Food-Inspections/4ijn-s7e5">Food Inspections</a>, downloaded 23 November 2026 (about 350 MB; the notebook downloads it itself).'),
          ("One row", "One health inspection of a licensed food business on one date."),
          ("Size", "226,404 inspections with a clear pass or fail (72.9% pass). After cleaning: 225,539 rows and 188 numeric features: coordinates, month, number of earlier inspections and 184 yes/no columns for inspection type, facility type and ZIP code.")],
    method="<p><b>Logistic regression</b>, because the outcome is yes/no and its coefficients turn into odds ratios that are easy to explain. Features are standardized so coefficients can be compared. A two-feature model is used for interpretation, then the full model, and finally three penalty strengths (C = 0.01, 1 and 100) are compared.</p>",
    result="<p>The full model is right <b>73.1%</b> of the time, barely more than the 72.9% you get by always guessing “pass”, and it catches only <b>8%</b> of real failures. The clearest signal is why the inspector came: an inspection triggered by a complaint has about <b>2.2 times the odds</b> of failing, and a re-inspection about 71% lower odds.</p>",
    learned="Because only about a quarter of inspections fail, accuracy could hardly rise above the “always pass” baseline: class imbalance hides how badly a model finds the rare class. Next I would give failures more weight (class weights, or pos_weight in a neural network) so the model is pushed to catch them."),

  dict(slug="diamond-prices", letter="C",
    title="What drives diamond prices?",
    short="Linear regression with diagnostics and dummy variables",
    dek="Multiple linear regression on a simulated market where the true answer is known, so the model can be checked against reality.",
    tags=["Python", "statsmodels", "seaborn", "Linear regression"], year="2026", team=None,
    img="02-diamond-prices-linear-regression/images/key_plot_residuals.png",
    img_alt="Residuals versus fitted price and a normal Q-Q plot of residuals",
    links=[("Notebook", f"{GH}/02-diamond-prices-linear-regression/diamond_prices_linear_regression.ipynb")],
    question="How much do carat weight, clarity and color each add to a diamond's price, and does a straight-line model describe price well?",
    data=[("Source", "A simulated dataset generated inside the notebook (random seed 42). The true price formula is known, so estimates can be checked against it."),
          ("One row", "One diamond."),
          ("Size", "200 rows and 4 variables: carat weight, clarity score (1–10), color grade (D best to G) and price in US dollars. Ten carat values were removed on purpose and filled with the mean.")],
    method="<p><b>Ordinary least squares</b> regression (statsmodels, checked against scikit-learn). Fit is measured with R², RMSE and MAE; a residuals-versus-fitted plot and a Q-Q plot check constant spread and normal errors. Color enters as dummy variables with grade D as the reference.</p>",
    result="<p>Carat and clarity alone explain <b>84% of the variation in price</b> (R² = 0.837, typical error about $720). Each extra carat adds about <b>$3,970</b> and each clarity point about <b>$340</b>, close to the true $4,000 and $350. Adding color raises R² to 0.876; grades F and G cost about $690–$800 less than D.</p>",
    learned="The most useful new idea for me was the dummy variable trap: if all four color grades get a column alongside the intercept, the columns add up to the intercept, the model cannot separate their effects, and one grade has to be dropped as the reference."),

  dict(slug="bookworm", letter="D",
    title="Bookworm: the Russian-language book market",
    short="Scraped 10,000 books, tested hypotheses, predicted genre",
    dek="Ten thousand books scraped from online libraries, cleaned of broken Cyrillic, tested with statistics and classified by genre from their descriptions.",
    tags=["BeautifulSoup", "scikit-learn", "Neural network", "Hypothesis tests", "Power BI"], year="2026",
    team="Team project with Tomiris Bakyt, Tomiris Yerzatkhan and Lailya Mukhambetova. My part: the web scraper and the machine learning models.",
    img="03-bookworm-russian-book-market/images/key_plot_confusion_matrix.png",
    img_alt="Confusion matrix of the tuned neural network across four genres",
    links=[("Notebook", f"{GH}/03-bookworm-russian-book-market/bookworm_analysis.ipynb"),
           ("Dataset (CSV)", f"{GH}/03-bookworm-russian-book-market/data/bookworm_dataset.csv"),
           ("Report (PDF)", f"{GH}/03-bookworm-russian-book-market/bookworm_report.pdf")],
    question="What patterns hide in a large Russian-language online library: which genres dominate, how book length differs by genre and over time, and can a book's genre be predicted from its description?",
    data=[("Source", 'Scraped from <a href="https://loveread.ec">loveread.ec</a> and <a href="https://www.flip.kz">flip.kz</a> with requests and BeautifulSoup, pausing between requests to spare the servers.'),
          ("One row", "One book."),
          ("Size", "10,194 books and 11 variables: title, genre, description, author, publisher, year, ISBN, pages, print run, format and language.")],
    method="""<ul><li><b>Cleaning:</b> repaired garbled Cyrillic text and numbers stored as text; most books had several genres, so only the first was kept.</li>
<li><b>Statistics:</b> t-tests, chi-square tests, ANOVA and proportion tests.</li>
<li><b>Prediction:</b> descriptions turned into word-importance scores (TF-IDF) plus numeric features, for the four largest genre groups (4,342 books). Logistic regression as the baseline against a small neural network, both tuned with cross-validation.</li></ul>""",
    result="<p>Fantasy and detective fiction dominate, and fantasy books are significantly longer than women's detective novels (ANOVA, p = 0.002). Genre can be read from the description: logistic regression is right <b>85%</b> of the time and the neural network <b>88%</b>. Fantasy is easiest to spot (94%), romance hardest (80%).</p>",
    learned="Cyrillic text was the main trap: the scraper had to solve encoding problems before any analysis could start. Predicting genre was hard because most books have several genres and I kept only the first. Tuning the number of neurons changed results more than switching to another type of model."),

  dict(slug="grid-stability", letter="E",
    title="Will the power grid stay stable?",
    short="A multi-task neural network against LightGBM",
    dek="One neural network that answers two questions at once about an electrical grid, put up against a strong, simple baseline.",
    tags=["PyTorch", "LightGBM", "Multi-task learning"], year="2026", team=None,
    img="04-grid-stability-multitask-network/images/key_plot.png",
    img_alt="Confusion matrices and ROC curves of the multi-task network and LightGBM",
    links=[("Notebook", f"{GH}/04-grid-stability-multitask-network/grid_stability_multitask_network.ipynb"),
           ("Open in Colab", "https://colab.research.google.com/github/moonicer/ds-portfolio/blob/main/04-grid-stability-multitask-network/grid_stability_multitask_network.ipynb"),
           ("Data: UCI", "https://archive.ics.uci.edu/dataset/471/electrical+grid+stability+simulated+data")],
    question="For a small grid with one power producer and three consumers, can we predict from its settings whether it will become unstable, and how far from stable it is?",
    data=[("Source", '<a href="https://archive.ics.uci.edu/dataset/471/electrical+grid+stability+simulated+data">Electrical Grid Stability Simulated Data</a>, UCI Machine Learning Repository; downloaded by the notebook.'),
          ("One row", "One simulated four-node grid."),
          ("Size", "10,000 rows. 12 inputs (reaction times, power produced or consumed, and price elasticity for each participant) plus 8 engineered features; 2 targets: the stability value and the stable/unstable label.")],
    method="<p>One <b>neural network with two outputs</b>, trained together: an “unstable?” prediction and the numeric stability value. Inputs pass through a Fourier-style embedding and three residual blocks; an extra loss term makes the two outputs agree. It is compared with <b>LightGBM</b> on a held-out 15% test set.</p>",
    result="<p>Both models classify grids almost perfectly (ROC-AUC 0.994 for the network, 0.993 for LightGBM). LightGBM misses slightly fewer unstable grids (2.3% vs 3.1%) and predicts the stability value far better (R\u00b2 0.96 vs 0.81). The network's two outputs agree 99.5% of the time, against 96.1% for two separate LightGBM models.</p>",
    table=[("Model", "ROC-AUC", "F1", "Unstable missed", "Stability R\u00b2", "Outputs agree"),
           ("Multi-task network", "0.9935", "0.968", "3.1%", "0.815", "99.5%"),
           ("LightGBM", "0.9935", "0.969", "2.3%", "0.957", "96.1%")],
    learned="A complex deep learning architecture did not clearly beat a standard gradient boosting model on tabular data, so I now always compare against a simple strong baseline. The multi-task design did bring one real benefit: its two predictions almost never contradict each other."),
]

SKILLS = [
  ("Python, pandas, NumPy", "Cleaning and reshaping data", ["B", "C", "D", "E"]),
  ("scikit-learn", "Regression, classification, cross-validation", ["B", "D"]),
  ("statsmodels, SciPy", "Linear models, hypothesis tests", ["C", "D"]),
  ("PyTorch", "Custom neural networks", ["E"]),
  ("LightGBM", "Gradient-boosted trees", ["A", "E"]),
  ("requests, BeautifulSoup", "Web scraping", ["D"]),
  ("matplotlib, seaborn, Power BI", "Charts and dashboards", ["B", "C", "D", "E"]),
  ("FastAPI, Docker, AWS", "Serving models in production", ["A"]),
  ("R, SQL, Git", "Coursework, databases, version control", []),
]

LEDGER = [
  ("Nov 2026", "BCC-HUB × MNU FinTech Hackathon", "Built an AI agent that checks software requirements for gaps and contradictions."),
  ("Nov 2026", "Femtech hackathon — Aldi", "Team app supporting mothers after childbirth; I built the 3D exercises section and reviewed the Kazakh text."),
  ("Oct 2026", "Decentrathon 6.0 — Grand Mobile challenge", 'Kazakh localization quality checks; I built the module that detects machine-translated text. <a href="https://github.com/moonicer/machine_trans_suspect">Code</a>'),
  ("Jul 2025", "Udacity — Data Analysis Fundamentals Nanodegree", '<a href="https://www.udacity.com/certificate/e/30041eac-4678-11f0-9a42-cfa2a423b72d">View certificate</a>'),
  ("Jun–Jul 2025", "Intern, Kyzylorda Hub Foundation", 'Completed courses and project-based assignments during a four-week internship. <a href="https://drive.google.com/file/d/1hNdM_C0YCdoIdoPcw9cM8SaatAEPmncE/view">View certificate</a>'),
  ("Mar 2025", "Product Bee × Tech Orda — 26-week program", '<a href="https://drive.google.com/file/d/1_8I0TuS09DAGsdVMvkeh4M89UCwSTCQB/view">View certificate</a>'),
  ("Verified", "HackerRank skill certificate", '<a href="https://www.hackerrank.com/certificates/iframe/518201f59ef2">View certificate</a>'),
  ("Now", "SDU University", "Statistics and Data Science student."),
]

def img_tag(p, prefix):
    src = p["img"] if p.get("img_remote") else prefix + p["img"]
    missing = "This plot appears once the notebook has been run and pushed."
    return (f'<img src="{E(src)}" alt="{E(p["img_alt"])}" loading="lazy" '
            f'onerror="this.replaceWith(Object.assign(document.createElement(\'span\'),{{className:\'missing\',textContent:\'{missing}\'}}))">')

def head(title, prefix):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="Data science portfolio of Aizere Dauletbayeva: regression, machine learning and data projects.">
{FONTS}
<link rel="stylesheet" href="{prefix}site/style.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23151412'/%3E%3Ctext x='32' y='47' font-family='Georgia,serif' font-size='44' font-weight='700' fill='%23efeee9' text-anchor='middle'%3ED%3C/text%3E%3Crect x='8' y='54' width='48' height='3' fill='%23c0182f'/%3E%3C/svg%3E">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="Data science portfolio of Aizere Dauletbayeva: regression, machine learning and deployed models.">
<meta property="og:type" content="website">
</head><body>"""

def masthead(prefix):
    return f"""<header class="mast wrap">
<div class="mast-top"><span>Almaty edition</span><span>Data science portfolio of Aizere Dauletbayeva</span><span>Price: one cup of tea</span></div>
<p class="title"><a href="{prefix}index.html">The Data Dispatch</a></p>
<nav class="nav" aria-label="Sections"><a href="{prefix}index.html#work">The evidence</a><a href="{prefix}index.html#skills">Lab report</a><a href="{prefix}index.html#record">The record</a><a href="{prefix}index.html#contact">Letters</a></nav>
</header>"""

def footer():
    return """<footer class="wrap foot"><span>Case closed. © 2026 Aizere Dauletbayeva.</span><span>Set in Newsreader and Archivo. Hosted for free on GitHub.</span></footer>"""

def hero_svg():
    rnd = random.Random(7)
    W, H, x0, x1, y0, y1 = 500, 400, 50, 470, 330, 60
    sx = lambda v: x0 + (v + 6) / 12 * (x1 - x0)
    sy = lambda p: y0 + (y1 - y0) * p
    pts = []
    for _ in range(70):
        v = rnd.uniform(-6, 6)
        p = 1 / (1 + math.exp(-v * 0.9))
        out = 1 if rnd.random() < p else 0
        pts.append(f'<circle cx="{sx(v):.1f}" cy="{sy(out) + rnd.uniform(-9, 9):.1f}" r="4.2"/>')
    curve = " ".join(f"{'M' if i == 0 else 'L'}{sx(v):.1f},{sy(1 / (1 + math.exp(-v * 0.9))):.1f}"
                     for i, v in enumerate([i / 10 for i in range(-60, 61)]))
    hatch = "".join(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y0}"/>' for x in range(x0, x1 + 1, 6))
    return f"""<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="fig1">
<title id="fig1">Illustration: an S-shaped logistic curve rising through dots at zero and one</title>
<defs><clipPath id="under"><path d="{curve} L{x1},{y0} L{x0},{y0} Z"/></clipPath></defs>
<g stroke="var(--hair)" stroke-width="1" clip-path="url(#under)">{hatch}</g>
<g stroke="var(--ink)" stroke-width="1"><line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}"/><line x1="{x0}" y1="{y1}" x2="{x0}" y2="{y0}"/>
<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke-dasharray="3 5"/></g>
<g fill="var(--paper)" stroke="var(--ink)" stroke-width="1.4">{''.join(pts)}</g>
<path d="{curve}" fill="none" stroke="var(--stamp)" stroke-width="3.5"/>
<g font-family="Archivo, sans-serif" font-size="14" fill="var(--ink)">
<text x="{x0 - 10}" y="{y0 + 5}" text-anchor="end">0</text><text x="{x0 - 10}" y="{y1 + 5}" text-anchor="end">1</text>
<text x="{(x0 + x1) / 2}" y="{y0 + 32}" text-anchor="middle">evidence →</text>
<text x="{x1 - 4}" y="{sy(0.86) + 4}" text-anchor="end" fill="var(--stamp)" font-weight="700">P(yes)</text></g>
</svg>"""

def index():
    feat = [p for p in PROJECTS if p.get("feature")]
    rest = [p for p in PROJECTS if not p.get("feature")]
    def card(p):
        cls = "ex feature" if p.get("feature") else "ex"
        text = (f'<div><p class="ex-label">Exhibit {p["letter"]} · {p["year"]}</p>'
                f'<h3><a href="site/{p["slug"]}.html">{E(p["title"])}</a></h3><p>{E(p["dek"])}</p>'
                + (f'<p><em>{E(p["team"])}</em></p>' if p.get("team") else "")
                + '<ul class="tags">' + "".join(f"<li>{E(t)}</li>" for t in p["tags"]) + "</ul>"
                f'<p class="more"><a href="site/{p["slug"]}.html">Open the case file →</a></p></div>')
        shot = f'<div class="shot"><span class="stamp">{"Lead story" if p.get("feature") else "Confirmed"}</span>{img_tag(p, "")}</div>'
        return f'<article class="{cls}">{shot}{text}</article>'
    idx = "".join(f'<li><a href="site/{p["slug"]}.html">{E(p["title"])}<small>Exhibit {p["letter"]} · {E(p["short"])}</small></a></li>' for p in PROJECTS)
    skills = "".join(f'<tr><td>{E(s)}</td><td>{E(u)}</td><td>' + (", ".join(
        f'<a href="site/{next(p["slug"] for p in PROJECTS if p["letter"] == l)}.html">{l}</a>' for l in ex) or "—") + "</td></tr>"
        for s, u, ex in SKILLS)
    ledger = "".join(f'<li><time>{E(d)}</time><div><h3>{E(t)}</h3><p>{x}</p></div></li>' for d, t, x in LEDGER)
    return head("Aizere Dauletbayeva — Data Science Portfolio", "") + masthead("") + f"""
<main class="wrap">
<section class="front" aria-label="Front page">
<div class="lead">
<p class="kicker">Front page</p>
<h1>Statistics student finds the signal in <em>messy</em> data</h1>
<p class="byline">By <b>Aizere Dauletbayeva</b> · Statistics and Data Science, SDU University</p>
<p class="first">I study Statistics and Data Science at SDU University in Kazakhstan. I like turning messy real-world data, from city health inspections to Cyrillic book catalogues, into clear answers with regression and machine learning.</p>
<p>I'm working toward becoming an AI/ML engineer who understands how models work under the hood, and who can tell when a model, or a language model, is wrong.</p>
<div class="btns"><a class="btn solid" href="#work">Read the evidence</a><a class="btn" href="#contact">Get in touch</a></div>
</div>
<figure><div class="plate photo"><img src="site/img/aizere_halftone.png" alt="Halftone newspaper-style portrait of Aizere Dauletbayeva wearing red headphones" width="737" height="921"></div>
<figcaption>Pictured: the analyst, headphones on, somewhere between a notebook and a deadline.</figcaption></figure>
<aside class="index" aria-label="In this edition"><h3>In this edition</h3><ol>{idx}</ol></aside>
</section>

<section class="sec" id="work">
<p class="kicker">The evidence</p><h2>Five cases, each with question, data, method and verdict</h2>
{''.join(card(p) for p in feat)}
<div class="exhibits">{''.join(card(p) for p in rest)}</div>
</section>

<section class="sec cols2" id="skills">
<div><p class="kicker">Lab report</p><h2>What's in the toolkit, and where it was found</h2><p>Every skill is linked to the exhibit where it was used, so you can check the evidence yourself.</p></div>
<div class="scroll"><table class="stack"><thead><tr><th>Tool</th><th>Used for</th><th>Exhibits</th></tr></thead><tbody>{skills}</tbody></table></div>
</section>

<section class="sec cols2" id="record">
<div><p class="kicker">The record</p><h2>Education, experience and certificates</h2><p>Hackathons, an internship and courses, newest first. Every certificate links to the original.</p></div>
<ol class="ledger">{ledger}</ol>
</section>

<section class="sec" id="contact">
<p class="kicker">Letters to the editor</p><h2>Have a dataset with a question in it? Write in.</h2>
<p>I'm open to internships and research projects in data science and machine learning.</p>
<div class="letters"><a class="btn solid" href="mailto:aizere1019@gmail.com">Email: aizere1019@gmail.com</a><a class="btn" href="https://www.linkedin.com/in/aizere-d-8bb7ba32a">LinkedIn</a><a class="btn" href="https://github.com/moonicer">GitHub: moonicer</a></div>
</section>
</main>
""" + footer() + "</body></html>"

def project(i, p):
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in p["data"])
    links = "".join(f'<a class="btn{" solid" if j == 0 else ""}" href="{E(u)}">{E(t)}</a>' for j, (t, u) in enumerate(p["links"]))
    tbl = ""
    if p.get("table"):
        h, *rows = p["table"]
        tbl = ('<div class="scroll result-table"><table class="stack"><thead><tr>' + "".join(f"<th>{E(c)}</th>" for c in h)
               + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{E(c)}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")
    prev, nxt = PROJECTS[i - 1], PROJECTS[(i + 1) % len(PROJECTS)]
    return head(f'{p["title"]} — Aizere Dauletbayeva', "../") + masthead("../") + f"""
<main class="wrap">
<section class="case-head">
<div><p class="kicker">Exhibit {p["letter"]} · Case file · {p["year"]}</p><h1>{E(p["title"])}</h1><p class="dek">{E(p["dek"])}</p>
{f'<p class="byline">{E(p["team"])}</p>' if p.get("team") else ""}
<div class="btns">{links}</div></div>
<div><div class="shot"><span class="stamp">Confirmed</span>{img_tag(p, "../")}</div></div>
</section>
<section class="case"><h2><small>The question</small>What we wanted to find out</h2><div class="body"><p>{E(p["question"])}</p></div></section>
<section class="case"><h2><small>The evidence</small>Data</h2><div class="body"><dl class="facts">{facts}</dl></div></section>
<section class="case"><h2><small>The procedure</small>Method</h2><div class="body">{p["method"]}</div></section>
<section class="case"><h2><small>The verdict</small>Main result</h2><div class="body"><div class="verdict">{p["result"]}{tbl}</div></div></section>
<section class="case"><h2><small>Case notes</small>What I learned</h2><div class="body"><p class="notes">{p["learned"] if p["learned"].startswith("<mark") else E(p["learned"])}</p></div></section>
<nav class="case-nav" aria-label="Other cases"><a href="{prev["slug"]}.html">← Exhibit {prev["letter"]}: {E(prev["title"])}</a><a href="../index.html#work">All exhibits</a><a href="{nxt["slug"]}.html">Exhibit {nxt["letter"]}: {E(nxt["title"])} →</a></nav>
</main>""" + footer() + "</body></html>"

os.makedirs(os.path.join(OUT, "site"), exist_ok=True)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(index())
for i, p in enumerate(PROJECTS):
    open(os.path.join(OUT, "site", p["slug"] + ".html"), "w", encoding="utf-8").write(project(i, p))
print("built", 1 + len(PROJECTS), "pages")
