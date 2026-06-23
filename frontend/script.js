
```javascript
const API_URL = 'http://localhost:8000';

async function fetchPrior() {
    const res = await fetch(`${API_URL}/prior`);
    return res.json();
}

async function displayPrior() {
    const prior = await fetchPrior();
    const container = document.getElementById('priorDisplay');
    container.innerHTML = '';
    for (const [key, value] of Object.entries(prior)) {
        const bar = document.createElement('span');
        bar.className = 'prior-bar';
        bar.textContent = `${key}: ${(value * 100).toFixed(1)}%`;
        bar.style.width = `${Math.max(20, value * 200)}px`;
        container.appendChild(bar);
    }
}

async function generateCandidates() {
    const status = document.getElementById('status');
    status.textContent = 'Generating...';
    try {
        const res = await fetch(`${API_URL}/generate`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ num_candidates: 10 })
        });
        const data = await res.json();
        renderResults(data);
        status.textContent = `Generated ${data.candidates.length} candidates`;
        await displayPrior();
    } catch (e) {
        status.textContent = 'Error: ' + e.message;
    }
}

function renderResults(data) {
    const container = document.getElementById('results');
    container.innerHTML = '';
    for (let i = 0; i < data.candidates.length; i++) {
        const f = data.candidates[i];
        const m = data.metrics[i];
        const b = data.bayesian[i];
        const div = document.createElement('div');
        div.className = `candidate ${b.is_nullified ? 'nullified' : ''}`;
        if (!b.is_nullified && b.total_score > 0.5) div.classList.add('selected');
        div.innerHTML = `
            <div class="expr">${f.expression}</div>
            <div class="score">
                GRA: C=${m.consistency.toFixed(2)}, S=${m.stability.toFixed(2)}, 
                R=${m.resonance.toFixed(2)}, N=${m.nullifiability.toFixed(2)} &nbsp;|&nbsp;
                Bayes: ${b.bayes_score.toFixed(3)} &nbsp;|&nbsp;
                Total: ${b.total_score.toFixed(3)} &nbsp;|&nbsp;
                Class: ${b.selected_class} ${b.is_nullified ? '🚫' : '✅'}
            </div>
        `;
        container.appendChild(div);
    }
}

document.getElementById('generateBtn').addEventListener('click', generateCandidates);
document.getElementById('updatePriorBtn').addEventListener('click', async () => {
    // In a real implementation, this would send selected results to /update_prior
    alert('Prior update simulation: run experiments/verify_theory.py for full workflow.');
});

// Initial load
displayPrior();
```

---

