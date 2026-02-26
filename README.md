# BNPL A/B Testing Simulation Project

This project simulates an end-to-end A/B testing pipeline for a Buy Now, Pay Later (BNPL) fintech product.  
The goal is to test whether a loss-framed repayment reminder increases on-time repayment rates.

---

## Project Overview

We simulate a fintech environment where users have:

- Income
- Credit score
- Loan amount
- Past late payment history

We then:

1. Estimate baseline repayment probability using a logistic-style model
2. Randomly assign users to Control (A) and Treatment (B)
3. Apply a behavioral treatment effect
4. Simulate repayment outcomes
5. Perform statistical hypothesis testing

---

## Hypothesis

**H₀ (Null Hypothesis):**  
The new repayment reminder has no effect on repayment rates.

**H₁ (Alternative Hypothesis):**  
The loss-framed repayment reminder increases on-time repayment rates.

---

## Experiment Design

| Group | Experience |
|--------|------------|
| A (Control) | Standard reminder: "Payment due in 3 days" |
| B (Treatment) | Loss-framed reminder: "Avoid $25 late fee — pay now" |

Users are randomly assigned to ensure causal validity.

---

## Statistical Method

We use a two-proportion z-test to compare repayment rates between groups.

The test computes:

- Difference in repayment rates
- Z-statistic
- P-value

If p-value < 0.05 → statistically significant effect.


### src/simulation.py
Generates synthetic fintech user data.

### src/modeling.py
Adds repayment probability and runs A/B treatment simulation.

### src/evaluation.py
Performs statistical testing and prints experiment results.

### main.py
Runs the full experiment pipeline.

---

## How to Run

From the project root:

```bash
python main.py
