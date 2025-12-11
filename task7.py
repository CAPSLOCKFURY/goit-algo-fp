import random

def get_theoretical_probabilities():
    """
    Обчислює точні теоретичні ймовірності для сум при киданні двох кубиків.
    """
    # Всього комбінацій 6 * 6 = 36
    total_combinations = 36
    probabilities = {}

    # Перебираємо всі можливі варіанти (1..6 для першого і 1..6 для другого)
    for d1 in range(1, 7):
        for d2 in range(1, 7):
            s = d1 + d2
            probabilities[s] = probabilities.get(s, 0) + 1

    # Перетворюємо кількості у відсотки
    for s in probabilities:
        probabilities[s] = (probabilities[s] / total_combinations) * 100

    return probabilities

def monte_carlo_simulation(num_simulations=1000000):
    """
    Симулює кидання кубиків num_simulations разів.
    """
    counts = {s: 0 for s in range(2, 13)}

    for _ in range(num_simulations):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        s = die1 + die2
        counts[s] += 1

    # Обчислюємо ймовірності у відсотках
    probabilities = {k: (v / num_simulations) * 100 for k, v in counts.items()}
    return probabilities

def print_comparison_table(mc_probs, theo_probs):
    print(f"{'Сума':<6} | {'Імовірність (Монте-Карло)':<25} | {'Імовірність (Теоретична)':<25} | {'Відхилення':<10}")
    print("-" * 75)

    for s in range(2, 13):
        mc_val = mc_probs[s]
        theo_val = theo_probs[s]
        diff = abs(mc_val - theo_val)

        print(f"{s:<6} | {mc_val:<24.2f}% | {theo_val:<24.2f}% | {diff:<9.2f}%")

if __name__ == "__main__":
    NUM_TRIALS = 1_000_000

    print(f"Запуск симуляції Монте-Карло з {NUM_TRIALS} кидків...")

    mc_probabilities = monte_carlo_simulation(NUM_TRIALS)

    theoretical_probabilities = get_theoretical_probabilities()

    print_comparison_table(mc_probabilities, theoretical_probabilities)