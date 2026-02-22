import numpy as np
import pandas as pd

def generate_data(n=10000):
    np.random.seed(42)

    data = pd.DataFrame({
        "income": np.random.normal(50000, 15000, n),
        "credit_score": np.random.normal(650, 70, n),
        "loan_amount": np.random.normal(300, 100, n),
        "past_late_payments": np.random.poisson(1, n)
    })

    return data
