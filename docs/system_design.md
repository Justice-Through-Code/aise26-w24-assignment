# System Design Document

## Architecture Diagram

Create a diagram showing how your system's components connect. You can modify the Mermaid example below or replace it with your own.

```mermaid
graph LR
    A[Input Data] --> B[Preprocessing]
    B --> C[Model]
    C --> D{Confidence Check}
    D -->|High confidence| E[Return Prediction]
    D -->|Low confidence| F[Fallback / Human Review]
```

> **TODO:** Update this diagram to reflect your system. Think about:
> - Where does data come from?
> - Where do predictions go?
> - What happens when the model isn't confident?

## Components and Responsibilities

List the main pieces of your system and what each one does.

| Component | Responsibility | Inputs | Outputs |
|-----------|---------------|--------|---------|
| Preprocessing | Clean and transform raw data into model-ready features | Raw CSV / JSON records | Feature matrix (NumPy array) |
| | | | |
| | | | |
| | | | |

> **TODO:** Add at least 2 more rows. Think about: the model itself, the conformal prediction layer, the fallback logic, any logging or monitoring you'd want.

## Tradeoffs

For each tradeoff, explain what you chose, what you didn't choose, why, and how you'd know if it was the wrong call.

### Tradeoff 1

- **Choice:**
- **Alternative:**
- **Why this choice:**
- **Failure signal** (how would you know this was the wrong call?):

### Tradeoff 2

- **Choice:**
- **Alternative:**
- **Why this choice:**
- **Failure signal:**

> **TODO:** Fill in at least 2 tradeoffs. Some ideas to get you thinking:
> - Simple model vs. complex model
> - Tight prediction intervals vs. wide ones
> - Rejecting uncertain predictions vs. always returning something
> - Speed vs. accuracy

## Failure Modes

What could go wrong? For each failure mode, describe what happens, how you'd detect it, and what the system should do.

| # | Failure Mode | Signal (how you'd detect it) | Response (what the system should do) |
|---|-------------|------------------------------|--------------------------------------|
| 1 | Model receives input far outside training distribution | Prediction interval is extremely wide or conformal score is high | Flag for human review; don't return an automated prediction |
| 2 | | | |
| 3 | | | |

> **TODO:** Add at least 2 more failure modes. Think about:
> - What if the data pipeline sends bad data?
> - What if the model's accuracy degrades over time?
> - What if a dependency (library, service) is unavailable?
