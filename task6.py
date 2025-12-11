def greedy_algorithm(items, budget):
    # Перетворюємо словник у список для зручності сортування
    # Структура: (назва, вартість, калорії, співвідношення)
    item_list = []
    for name, data in items.items():
        ratio = data["calories"] / data["cost"]
        item_list.append({
            "name": name,
            "cost": data["cost"],
            "calories": data["calories"],
            "ratio": ratio
        })

    item_list.sort(key=lambda x: x["ratio"], reverse=True)

    total_calories = 0
    total_cost = 0
    chosen_items = []

    for item in item_list:
        if total_cost + item["cost"] <= budget:
            chosen_items.append(item["name"])
            total_cost += item["cost"]
            total_calories += item["calories"]

    return chosen_items, total_calories, total_cost


def dynamic_programming(items, budget):
    names = list(items.keys())
    costs = [items[name]["cost"] for name in names]
    calories = [items[name]["calories"] for name in names]
    n = len(items)

    K = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(budget + 1):
            cost = costs[i - 1]
            cal = calories[i - 1]

            if cost <= w:
                # Вибираємо максимум між:
                # 1. Не брати поточну страву (значення з попереднього рядка)
                # 2. Взяти поточну страву (її калорії + оптимальне значення для залишку бюджету)
                K[i][w] = max(K[i - 1][w], K[i - 1][w - cost] + cal)
            else:
                # Якщо страва задорога для поточного ліміту w, беремо значення попередньої
                K[i][w] = K[i - 1][w]

    # Відновлення набору страв (Backtracking)
    chosen_items = []
    w = budget
    for i in range(n, 0, -1):
        # Якщо значення відрізняється від значення над ним, значить ми взяли цей елемент
        if K[i][w] != K[i - 1][w]:
            item_name = names[i - 1]
            chosen_items.append(item_name)
            w -= costs[i - 1]

    total_calories = K[n][budget]
    # Обчислюємо фінальну вартість для виводу
    total_cost = sum(items[item]["cost"] for item in chosen_items)

    return chosen_items, total_calories, total_cost


items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

# Встановлюємо бюджет, наприклад 100
budget_limit = 100

print(f"Бюджет: {budget_limit}\n")

greedy_items, greedy_cal, greedy_cost = greedy_algorithm(items, budget_limit)
print(f"--- Жадібний алгоритм ---")
print(f"Обрані страви: {greedy_items}")
print(f"Сумарна калорійність: {greedy_cal}")
print(f"Витрачено коштів: {greedy_cost}\n")

dp_items, dp_cal, dp_cost = dynamic_programming(items, budget_limit)
print(f"--- Динамічне програмування ---")
print(f"Обрані страви: {dp_items}")
print(f"Сумарна калорійність: {dp_cal}")
print(f"Витрачено коштів: {dp_cost}")