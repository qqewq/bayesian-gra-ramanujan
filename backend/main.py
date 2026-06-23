
```python
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import uvicorn

from models import GenerateRequest, GenerateResponse, FormulaCandidate, GRAMetrics, BayesianResult
from ramanujan_generator import RamanujanGenerator
from gra_bayes_layer import GRABayesLayer

app = FastAPI(title="Bayesian GRA-Ramanujan API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

generator = RamanujanGenerator()
gra_bayes = GRABayesLayer()

@app.post("/generate", response_model=GenerateResponse)
async def generate_candidates(request: GenerateRequest):
    """Generate formula candidates with GRA + Bayesian evaluation."""
    # Update prior if provided
    if request.prior is not None:
        # Simple prior update from request
        for i, h in enumerate(gra_bayes.hypotheses):
            if h in request.prior:
                gra_bayes.prior[i] = request.prior[h]
        gra_bayes.prior /= np.sum(gra_bayes.prior)
    
    # Generate candidates
    candidates = generator.generate(request.num_candidates)
    
    # Evaluate each candidate
    metrics_list = []
    bayesian_list = []
    for f in candidates:
        metrics, bayes = gra_bayes.evaluate(f)
        metrics_list.append(metrics)
        bayesian_list.append(bayes)
    
    return GenerateResponse(
        candidates=candidates,
        metrics=metrics_list,
        bayesian=bayesian_list
    )

@app.post("/update_prior")
async def update_prior(results: List[BayesianResult]):
    """Update prior based on selected results."""
    gra_bayes.update_prior(results)
    return {"status": "updated", "prior": {h: float(p) for h, p in zip(gra_bayes.hypotheses, gra_bayes.prior)}}

@app.get("/prior")
async def get_prior():
    """Get current prior distribution."""
    return {h: float(p) for h, p in zip(gra_bayes.hypotheses, gra_bayes.prior)}

@app.get("/hypotheses")
async def get_hypotheses():
    """Get list of hypotheses."""
    return {"hypotheses": gra_bayes.hypotheses}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

---
