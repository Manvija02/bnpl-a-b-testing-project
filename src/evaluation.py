from statsmodels.stats.proportion import proportions_ztest

def evaluate_results(data):
    group_means = data.groupby("group")["repaid_on_time"].mean()

    print("\nRepayment Rate by Group:")
    print(group_means)

    count = data.groupby("group")["repaid_on_time"].sum()
    nobs = data.groupby("group")["repaid_on_time"].count()

    stat, pval = proportions_ztest(count, nobs)

    print("\nZ-Statistic:", stat)
    print("P-Value:", pval)

    if pval < 0.05:
        print("\nResult is statistically significant.")
    else:
        print("\nResult is NOT statistically significant.")
