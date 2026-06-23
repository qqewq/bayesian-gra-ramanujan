
```python
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

import json
import random
from typing import List, Dict
from models import FormulaCandidate, GRAMetrics, BayesianResult
from gra_bayes_layer import GRABayesLayer
from ramanujan_generator import RamanujanGenerator

def run_experiment(num_iterations: int = 20, candidates_per_iter: int = 10) -> Dict:
    """Run a full experiment with prior evolution."""
    generator = RamanujanGenerator()
    gra_bayes = GRABayesLayer()
    
    history = {
        'iterations': [],
        'prior_evolution': [],
        'best_scores': [],
        'nullification_rates': [],
        'discovered_classes': []
    }
    
    for k in range(num_iterations):
        # Generate
        candidates = generator.generate(candidates_per_iter)
        
        # Evaluate
        metrics_list = []
        bayesian_list = []
        for f in candidates:
            metrics, bayes = gra_bayes.evaluate(f)
            metrics_list.append(metrics)
            bayesian_list.append(bayes)
        
        # Select non-nullified
        selected = [b for b in bayesian_list if not b.is_nullified]
        selected_indices = [i for i, b in enumerate(bayesian_list) if not b.is_nullified]
        
        # Update prior
        gra_bayes.update_prior(selected)
        
        # Record history
        history['iterations'].append(k)
        history['prior_evolution'].append({h: float(p) for h, p in zip(gra_bayes.hypotheses, gra_bayes.prior)})
        best_total = max(b.total_score for b in bayesian_list) if bayesian_list else 0
        history['best_scores'].append(best_total)
        null_rate = sum(1 for b in bayesian_list if b.is_nullified) / len(bayesian_list)
        history['nullification_rates'].append(null_rate)
        
        # Most common selected class
        if selected:
            classes = [b.selected_class for b in selected]
            from collections import Counter
            most_common = Counter(classes).most_common(1)
            history['discovered_classes'].append(most_common[0][0] if most_common else 'none')
        else:
            history['discovered_classes'].append('none')
    
    return history

if __name__ == "__main__":
    print("Running Bayesian GRA-Ramanujan experiment...")
    results = run_experiment(num_iterations=20, candidates_per_iter=10)
    
    # Save results
    os.makedirs('results', exist_ok=True)
    with open('results/experiment_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"Experiment complete. Results saved to results/experiment_results.json")
    print(f"Final prior: {results['prior_evolution'][-1]}")
    print(f"Best score trend: {results['best_scores'][:5]}...")
    print(f"Nullification rate trend: {results['nullification_rates'][:5]}...")
```

---

