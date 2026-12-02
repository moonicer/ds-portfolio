# Will the power grid stay stable? A multi-task neural network

**Notebook:** [grid_stability_multitask_network.ipynb](grid_stability_multitask_network.ipynb) · [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/moonicer/ds-portfolio/blob/main/04-grid-stability-multitask-network/grid_stability_multitask_network.ipynb)

## Question
For a small electrical grid with one power producer and three consumers, can we predict from its settings whether it will become unstable, and how far from stable it is?

## Data
- **Source:** [Electrical Grid Stability Simulated Data](https://archive.ics.uci.edu/dataset/471/electrical+grid+stability+simulated+data), UCI Machine Learning Repository. The notebook downloads it automatically.
- **One row:** one simulated 4-node grid (one producer, three consumers).
- **Size:** 10,000 rows. 12 input variables: reaction times of the participants (`tau1`–`tau4`), power produced or consumed (`p1`–`p4`) and price elasticity (`g1`–`g4`). 2 targets: `stab`, a number where positive means unstable, and `stabf`, the stable/unstable label. I added 8 engineered features, such as elasticity divided by reaction time for each participant.

## Method
One neural network with two outputs, trained jointly: a yes/no "unstable" prediction and the numeric `stab` value. Inputs pass through a Fourier-style embedding, which helps networks with smooth numeric features, then three residual blocks. An extra loss term makes the two outputs agree with each other (a positive `stab` should mean "unstable"). The model is compared with LightGBM, a strong standard method for tables of numbers, on a held-out 15% test set.

## Main result
Both models classify grids almost perfectly: ROC-AUC 0.9935 for each, and the network is even marginally ahead (0.99353 vs 0.99348). LightGBM still misses fewer unstable grids (2.3% vs 3.1%) and predicts the stability value much better (R² 0.96 vs 0.81). The network's two outputs agree with each other 99.5% of the time vs 96.1% for two separate LightGBM models, which is what the consistency loss was designed for.

| Model | ROC-AUC | F1 | Missed unstable grids | `stab` R² | Outputs agree |
|---|---|---|---|---|---|
| Multi-task network | 0.9935 | 0.968 | 3.1% | 0.815 | 99.5% |
| LightGBM | 0.9935 | 0.969 | 2.3% | 0.957 | 96.1% |

![Confusion matrices and ROC curves of both models](images/key_plot.png)

## What I learned
A complex deep learning architecture did not clearly beat a standard gradient boosting baseline on tabular data, so it is important to always compare against a simple strong baseline. The multi-task design did bring one real benefit: its two predictions are almost always consistent with each other.
