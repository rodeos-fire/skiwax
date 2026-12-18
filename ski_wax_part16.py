# === Stage 16: Недельный отчёт ===
# Project: SkiWax
def build_ski_wax_report(skis, waxes, temperatures):
    """
    Недельный отчёт SkiWax: лыжи, мази, температуры и результаты.

    skis - список словарей: модель, длина, жёсткость, дата заточки.
    waxes - список словарей: название, тип, температура применения.
    temperatures - список температур (по дням недели).
    Возвращает строку текстовой таблицы.
    """
    days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]

    lines = []
    lines.append("=== SkiWax weekly report ===")
    lines.append("")

    lines.append("Week temperatures:")
    lines.append("  " + " | ".join(f"{d}: {t}C" for d, t in zip(days, temperatures)))
    lines.append("")

    lines.append("SKIS:")
    for ski in skis:
        line = (
            f"  model={ski.get('model', 'N/A'):15} "
            f"len={ski.get('length', 'N/A'):>4} mm "
            f"stiff={ski.get('stiffness', 'N/A'):>5} "
            f"sharpened={ski.get('sharpened', 'N/A')}"
        )
        lines.append(line)
    lines.append("")

    lines.append("WAXES:")
    for wax in waxes:
        line = (
            f"  {wax.get('name', 'N/A'):15} "
            f"type={wax.get('type', 'N/A'):10} "
            f"apply_temp={wax.get('temp', 'N/A')}C"
        )
        lines.append(line)
    lines.append("")

    lines.append("RESULTS:")
    for day in days:
        line = f"  {day}: " + " | ".join(
            str(temps[i]) for i in range(len(temps))
        )
        lines.append(line)

    return "\n".join(lines)


if __name__ == "__main__":
    skis = [
        {"model": "Redline X", "length": 185, "stiffness": 8, "sharpened": "2024-01-05"},
        {"model": "Nordic Pro", "length": 190, "stiffness": 5, "sharpened": "2024-01-06"},
    ]
    waxes = [
        {"name": "Hot 40", "type": "fluoro", "temp": 40},
        {"name": "Cold 10", "type": "hydrocarbon", "temp": 10},
    ]
    temperatures = [-2, 0, 1, 3, 5, 2, -1]
    print(build_ski_wax_report(skis, waxes, temperatures))
