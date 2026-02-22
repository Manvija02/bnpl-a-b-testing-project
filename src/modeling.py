import numpy as np

def add_repayment_probability(data):
    logit = (
        0.00002 * data["income"] +
        0.005 * data["credit_score"] -
        0.3 * data["past_late_payments"] -
        5
    )

    prob_repay = 1 / (1 + np.exp(-logit))
    data["baseline_prob"] = prob_repay

    return data


def run_ab_test(data, treatment_effect=0.05):
    # Random assignment
    data["group"] = np.random.choice(["A", "B"], size=len(data))

    data["final_prob"] = data["baseline_prob"]

    # Add treatment effect to Group B
    data.loc[data["group"] == "B", "final_prob"] += treatment_effect
    data["final_prob"] = data["final_prob"].clip(0, 1)

    # Simulate actual repayment
    data["repaid_on_time"] = np.random.binomial(1, data["final_prob"])

    return data
