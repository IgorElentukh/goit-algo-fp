def greedy_algorithm(menu, budget):
    ratio_items = []
    chosen_items = []
    total_calories = 0
    current_budget = budget

    for name, info in menu.items():
        cost = info["cost"]
        calories = info["calories"]
        ratio = calories / cost
        ratio_items.append((name, cost, calories, ratio))

    ratio_items.sort(key=lambda x: x[3], reverse=True)

    for name, cost, calories, ratio in ratio_items:
        if current_budget >= cost:
            chosen_items.append(name)
            total_calories += calories
            current_budget -= cost

    return {
        "items": chosen_items,
        "total_calories": total_calories,
        "rest": current_budget,
    }


def dynamic_programming(menu, budget):
    names = list(menu.keys())
    costs = [menu[name]["cost"] for name in names]
    calories = [menu[name]["calories"] for name in names]
    n = len(names)
    chosen_items = []

    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, budget + 1):
            if costs[i - 1] <= w:
                dp[i][w] = max(
                    calories[i - 1] + dp[i - 1][w - costs[i - 1]], dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    w = budget

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen_items.append(names[i - 1])
            w -= costs[i - 1]

    return {
        "items": chosen_items[::-1],
        "total_calories": dp[n][budget],
        "rest": w,
    }


if __name__ == "__main__":
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350},
    }

    budget = 100

    print(f"\n*** Результати для бюджету {budget} грн ***")

    greedy_res = greedy_algorithm(items, budget)
    print("\nЖадібний алгоритм:")
    print(f"  Обрані страви: {greedy_res['items']}")
    print(f"  Загальна калорійність: {greedy_res['total_calories']} ккал")
    print(f"  Залишок бюджету: {greedy_res['rest']} грн")

    print("\nДинамічне програмування:")
    dp_res = dynamic_programming(items, budget)
    print(f"  Обрані страви: {dp_res['items']}")
    print(f"  Загальна калорійність: {dp_res['total_calories']} ккал")
    print(f"  Залишок бюджету: {dp_res['rest']} грн")