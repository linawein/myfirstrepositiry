import json
import random

ACTIONS = {"w": "Збільшити", "s": "Зменшити", "0": "Вийти"}


def move(position, action):
    """Повертає нове число гравця після натискання кнопки."""
    if action == "w":
        return position + 10
    if action == "s":
        return position - 10
    return position


def get_hint(position, target):
    """Порівнює число гравця із загаданим."""
    if position < target:
        return "Загадане число більше"
    if position > target:
        return "Загадане число менше"
    return "Вгадано!"


def main():
    name = input("Введіть своє ім'я: ")
    target = random.choice(range(10, 101, 10))
    position = 50
    statistics = {}

    print(f"{name}, тобі доступні наступні дії:")
    for key, value in ACTIONS.items():
        print(f"{key}: {value}")

    while position != target:
        print(f"Твоє число: {position}. {get_hint(position, target)}")
        action = input("Вибери дію: ")

        if action not in ACTIONS:
            print("Невідома дія, спробуй ще раз")
            continue

        statistics[action] = statistics.get(action, 0) + 1
        if action == "0":
            break
        position = move(position, action)

    print(f"Гра завершена. Було загадано число {target}")

    print("Статистика дій:")
    for key, value in statistics.items():
        print(f"{ACTIONS[key]}: {value} разів")

    steps = statistics.get("w", 0) + statistics.get("s", 0)
    with open("results.json", "w", encoding="utf-8") as f:
        json.dump({"ім'я": name, "кроків": steps}, f, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    main()
