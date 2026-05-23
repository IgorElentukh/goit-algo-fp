import random
import matplotlib.pyplot as plt

analytical_probabilities = {
    2: 2.78,
    3: 5.56,
    4: 8.33,
    5: 11.11,
    6: 13.89,
    7: 16.67,
    8: 13.89,
    9: 11.11,
    10: 8.33,
    11: 5.56,
    12: 2.78,
}


def simulate_dice_rolls(num_rolls):
    sum_counts = {i: 0 for i in range(2, 13)}

    for _ in range(num_rolls):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        total_sum = dice1 + dice2
        sum_counts[total_sum] += 1

    return sum_counts


if __name__ == "__main__":
    num_rolls = 100000
    counts = simulate_dice_rolls(num_rolls)

    print(f"\nРезультати симуляції Монте-Карло для {num_rolls} кидків:")
    print("-" * 85)
    print(
        f"{'Сума':<6} | {'Кількість появ':<16} | {'Монте-Карло (%)':<17} | {'Теорія (%)':<11} | {'Похибка'}"
    )
    print("-" * 85)

    for s in range(2, 13):
        appearances = counts[s]
        mc_val = (appearances / num_rolls) * 100 
        theory_val = analytical_probabilities[s]
        diff = abs(mc_val - theory_val) 

        print(
            f"{s:<6} | {str(appearances):<16} | {mc_val:<18.2f}| {theory_val:<12.2f}| {diff:.2f}"
        )
    print("-" * 85)
