# === Stage 9: Слияние записей ===
# Project: SkiWax
def merge_skis(ski_a, ski_b, field_names):
    """
    Объединяет две записи «лыжи» по списку полей.
    Для каждого поля выбирает победителя:
      - строка победнее (лексикографически меньше)
      - число победнее (меньше по модулю)
      - дата победнее (позже)
    Возвращает новый слов-дик, содержащий победителей.
    """
    result = {}

    def better(a, b):
        if isinstance(a, str) or isinstance(b, str):
            return a if a <= b else b
        if isinstance(a, (int, float)) or isinstance(b, (int, float)):
            return a if abs(a) <= abs(b) else b
        if hasattr(a, "date") and hasattr(b, "date"):
            return a if a.date >= b.date else b
        return a if a >= b else b

    for field in field_names:
        result[field] = better(ski_a.get(field), ski_b.get(field))

    return result


if __name__ == "__main__":
    ski_a = {
        "model": "Völkl",
        "length": 185,
        "stiffness": 9,
        "sharpening_date": date(2024, 1, 10),
    }
    ski_b = {
        "model": "Fischer",
        "length": 190,
        "stiffness": 7,
        "sharpening_date": date(2024, 3, 5),
    }

    merged = merge_skis(ski_a, ski_b, ["model", "length", "stiffness", "sharpening_date"])
    print(merged)
