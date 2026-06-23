
```python
from pydantic import BaseModel
from typing import List, Optional

class FormulaCandidate(BaseModel):
    id: str
    expression: str
    lhs: str
    rhs: str

class GRAMetrics(BaseModel):
    consistency: float      # C(f)
    stability: float        # S(f)
    resonance: float        # R(f)
    nullifiability: float   # N(f)

class BayesianResult(BaseModel):
    posterior: dict         # {H_i: probability}
    bayes_score: float
    total_score: float
    is_nullified: bool
    selected_class: Optional[str]

class GenerateRequest(BaseModel):
    num_candidates: int = 10
    prior: Optional[dict] = None

class GenerateResponse(BaseModel):
    candidates: List[FormulaCandidate]
    metrics: List[GRAMetrics]
    bayesian: List[BayesianResult]
```

---

