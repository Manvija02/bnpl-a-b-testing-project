from src.simulation import generate_data
from src.modeling import add_repayment_probability, run_ab_test
from src.evaluation import evaluate_results


def main():
    data = generate_data()

    data = add_repayment_probability(data)

    data = run_ab_test(data)

    evaluate_results(data)


if __name__ == "__main__":
    main()