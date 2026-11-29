# === Stage 8: Группировка ===
# Project: SkiWax
def group_by_length(skis):
    groups = {}
    for ski in skis:
        key = ski["length"]
        groups.setdefault(key, []).append(ski)
    return groups


def count_by_length(skis):
    counts = {}
    for ski in skis:
        key = ski["length"]
        counts[key] = counts.get(key, 0) + 1
    return counts


def print_length_summary(skis):
    counts = count_by_length(skis)
    for length in sorted(counts):
        print(f"длина {length} см: {counts[length]} пар")


if __name__ == "__main__":
    sample = [
        {"model": "Rossignol", "length": 185, "stiffness": "medium", "sharpened": "2024-01-05"},
        {"model": "Fischer", "length": 185, "stiffness": "soft", "sharpened": "2024-01-06"},
        {"model": "Head", "length": 190, "stiffness": "hard", "sharpened": "2024-01-07"},
        {"model": "Atomic", "length": 185, "stiffness": "medium", "sharpened": "2024-01-08"},
    ]
    print_length_summary(sample)
