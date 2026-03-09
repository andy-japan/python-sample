# ライプニッツの公式による円周率近似
# Leibniz formula for π approximation

def leibniz_pi(n_terms: int) -> float:
    """
    Calculate an approximation of π using the Leibniz formula.
    Args:
        n_terms (int): Number of terms to sum.
    Returns:
        float: Approximate value of π.
    """
    pi_over_4 = 0.0
    for k in range(n_terms):
        pi_over_4 += ((-1) ** k) / (2 * k + 1)
    return pi_over_4 * 4

if __name__ == "__main__":
    terms = 1000000  # Change this for more/less accuracy
    approx_pi = leibniz_pi(terms)
    print(f"Leibniz approximation of π with {terms} terms: {approx_pi}")
