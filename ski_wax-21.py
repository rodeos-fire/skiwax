# === Stage 21: Текстовая гистограмма ===
# Project: SkiWax
def render_stiffness_histogram(skis):
    buckets = {'0-5': 0, '6-10': 0, '11-15': 0, '16-20': 0}
    for ski in skis:
        value = ski.get('stiffness', 0)
        if value <= 5:
            buckets['0-5'] += 1
        elif value <= 10:
            buckets['6-10'] += 1
        elif value <= 15:
            buckets['11-15'] += 1
        else:
            buckets['16-20'] += 1
    return buckets


def render_stiffness_bar_chart(skis):
    buckets = render_stiffness_histogram(skis)
    max_count = max(buckets.values(), default=1)
    if max_count == 0:
        return "Нет данных по жёсткости"
    width = 20
    lines = []
    for label, count in buckets.items():
        bar_length = int((count / max_count) * width)
        lines.append(f"{label:>8}: {'#' * bar_length} {count}")
    return '\n'.join(lines)


def render_stiffness_text_report(skis):
    buckets = render_stiffness_histogram(skis)
    total = sum(buckets.values())
    if total == 0:
        return "Нет данных по жёсткости"
    lines = []
    for label, count in buckets.items():
        percentage = (count / total) * 100
        lines.append(f"{label}: {count} {percentage:.1f}%")
    return '\n'.join(lines)
