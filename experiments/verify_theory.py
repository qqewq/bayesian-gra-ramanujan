
```python
"""
Verification of theoretical properties from the paper:
- Monotonicity of confidence (Theorem 1)
- Regularization of nullification (Theorem 2)
- Connection to GRA (Theorem 3)
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

import json
import numpy as np
from typing import Dict, List
from gra_bayes_layer import GRABayesLayer
from models import BayesianResult

def verify_monotonicity():
    """Test that if average posterior > prior, prior increases."""
    layer = GRABayesLayer()
    initial_prior = layer.prior.copy()
    
    # Create synthetic results where H0 has high posterior
    synthetic_results = []
    for _ in range(10):
        post = {h: 0.1 for h in layer.hypotheses}
        post[layer.hypotheses[0]] = 0.6
        synthetic_results.append(BayesianResult(
            posterior=post,
            bayes_score=0.5,
            total_score=0.5,
            is_nullified=False,
            selected_class=layer.hypotheses[0]
        ))
    
    layer.update_prior(synthetic_results)
    new_prior = layer.prior
    
    print("=== Monotonicity Verification ===")
    print(f"Initial prior for H0: {initial_prior[0]:.4f}")
    print(f"Updated prior for H0: {new_prior[0]:.4f}")
    assert new_prior[0] > initial_prior[0], "Monotonicity failed: prior did not increase"
    print("✅ Monotonicity: PASSED")
    return True

def verify_nullification_threshold():
    """Test that formulas below threshold are nullified."""
    layer = GRABayesLayer()
    
    # Create a formula with very low metrics
    from models import FormulaCandidate, GRAMetrics
    low_metrics = GRAMetrics(
        consistency=0.1,
        stability=0.1,
        resonance=0.1,
        nullifiability=0.9
    )
    
    # Manually compute posterior and check nullification
    post = layer.posterior(low_metrics)
    max_post = max(post.values())
    b_score = layer.bayes_score(post)
    t_score = layer.total_score(low_metrics, b_score)
    
    is_nullified = (max_post < layer.theta_post) or (t_score < layer.tau_null)
    
    print("\n=== Nullification Threshold Verification ===")
    print(f"Max posterior: {max_post:.4f} (threshold: {layer.theta_post})")
    print(f"Total score: {t_score:.4f} (threshold: {layer.tau_null})")
    print(f"Is nullified: {is_nullified}")
    assert is_nullified, "Nullification threshold failed"
    print("✅ Nullification: PASSED")
    return True

def verify_gra_connection():
    """Test that lambda=0 reduces to GRA-only."""
    layer = GRABayesLayer()
    layer.lambda_bayes = 0.0  # Turn off Bayesian contribution
    
    from models import FormulaCandidate
    candidate = FormulaCandidate(id="test", expression="test", lhs="a", rhs="b")
    metrics, bayes = layer.evaluate(candidate)
    
    # When lambda=0, total_score should equal gra_score
    gra_only = layer.gra_score(metrics)
    
    print("\n=== GRA Connection Verification ===")
    print(f"GRA score: {gra_only:.4f}")
    print(f"Total score (lambda=0): {bayes.total_score:.4f}")
    assert abs(gra_only - bayes.total_score) < 1e-6, "GRA connection failed"
    print("✅ GRA Connection: PASSED")
    return True

if __name__ == "__main__":
    print("=" * 50)
    print("THEORETICAL VERIFICATION OF BAYESIAN GRA-RAMANUJAN")
    print("=" * 50)
    
    results = {
        "monotonicity": verify_monotonicity(),
        "nullification": verify_nullification_threshold(),
        "gra_connection": verify_gra_connection()
    }
    
    # Save verification results
    os.makedirs('results', exist_ok=True)
    with open('results/verification_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print("\n" + "=" * 50)
    print(f"VERIFICATION COMPLETE: {sum(results.values())}/{len(results)} tests passed")
    print("=" * 50)
```

---

