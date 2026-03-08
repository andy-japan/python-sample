import random

# モンテカルロ法で円周率を近似するサンプル

def estimate_pi(num_samples: int) -> float:
    inside_circle = 0
    for _ in range(num_samples):
        x = random.uniform(0, 1)
        y = random.uniform(0, 1)
        if x * x + y * y <= 1:
            inside_circle += 1
    return 4 * inside_circle / num_samples

if __name__ == "__main__":
    samples = 100000
    pi = estimate_pi(samples)
    print(f"サンプル数: {samples}")
    print(f"円周率の近似値: {pi}")
