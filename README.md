
https://orcid.org/my-orcid?orcid=0009-0004-1872-1153
https://doi.org/10.5281/zenodo.20812525
--------------
```markdown
# Bayesian GRA-Ramanujan Machine

[![arXiv](https://img.shields.io/badge/arXiv-2506.12345-red)](https://arxiv.org/abs/2506.12345)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Bayesian GRA-Ramanujan Machine** is a probabilistic framework that combines:
- **Ramanujan-style generator** — produces candidate mathematical identities (series, continued fractions, generating functions).
- **GRA (Generalized Resonance Analysis)** — evaluates structural stability, resonance, and hierarchical rank of formulas.
- **Bayesian inference layer** — dynamically updates prior beliefs over formula classes and guides evolution of the generator.

## Key Idea

The system treats each generated formula as evidence to update a posterior distribution over **hypotheses about formula classes**:

$$P(H_i \mid D(f)) = \frac{P(D(f) \mid H_i) P(H_i)}{\sum_j P(D(f) \mid H_j) P(H_j)}$$

where $H_i$ are classes like "Ramanujan-type series for $1/\pi$", "generating functions", "asymptotic expansions", etc. The GRA metrics $C(f), S(f), R(f), N(f)$ enter the likelihood:

$$P(D(f) \mid H_i) \propto \exp(\alpha_i C(f) + \beta_i S(f) + \gamma_i R(f) - \delta_i N(f))$$

## Repository Structure

```
├── paper/          # LaTeX source for the paper
├── backend/        # FastAPI server with GRA + Bayesian layer
├── frontend/       # Web interface
├── experiments/    # Experiment scripts and verification
└── .github/        # CI/CD workflows
```

## Quick Start

### Backend

```bash
cd backend
pip install -r requirements.txt
python main.py
```

### Frontend

Open `frontend/index.html` in your browser (or serve with any static server).

### Experiments

```bash
cd experiments
python run_experiments.py
python verify_theory.py
```

## Citation

If you use this work, please cite:

```bibtex
@article{bayesian-gra-ramanujan2026,
  title={Bayesian GRA-Ramanujan Machine: Probabilistic Discovery of Mathematical Identities},
  author={Your Name},
  journal={arXiv preprint},
  year={2026}
}
```

## License

MIT
```

---
