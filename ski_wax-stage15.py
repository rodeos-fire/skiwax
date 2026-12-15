# === Stage 15: Общая сводка ===
# Project: SkiWax
from collections import Counter
from datetime import datetime


def summarize_skis(skis):
    total = len(skis)
    by_length = Counter(s["length"] for s in skis)
    latest = sorted(skis, key=lambda s: s["sharpened_date"])
    return total, by_length, latest


def analyze_skis(skis):
    total, by_length, latest = summarize_skis(skis)
    print(f"Всего пар лыж: {total}")
    print("Распределение по длине (мм):")
    for length in sorted(by_length):
        print(f"  {length} мм: {by_length[length]}")
    print(f"Самые свежие записи о заточке (последние 5):")
    for ski in latest[:5]:
        print(f"  модель={ski['model']}, длина={ski['length']} мм, "
              f"заточка={ski['sharpened_date']}")
    return total, by_length, latest
