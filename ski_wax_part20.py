# === Stage 20: Подбор мази ===
# Project: SkiWax
def classify_wax(temperature, humidity):
    """Классифицирует тип мази по температуре и влажности снега."""
    if temperature <= -10:
        hardness = "жёсткая"
    elif temperature <= 0:
        hardness = "средняя"
    else:
        hardness = "мягкая"

    if humidity >= 60:
        moisture = "влагоёмкая"
    elif humidity <= 20:
        moisture = "гидрофобная"
    else:
        moisture = "универсальная"

    return f"{hardness}_{moisture}"


def recommend_wax(temperature, humidity):
    """Рекомендует конкретную мазь для данных условий."""
    category = classify_wax(temperature, humidity)

    if "жёсткая" in category:
        if "влагоёмкая" in category:
            return "Wax Arctic Grip 7"
        else:
            return "Wax Arctic Dry 7"
    elif "средняя" in category:
        if "влагоёмкая" in category:
            return "Wax Alpine Grip 5"
        else:
            return "Wax Alpine Dry 5"
    else:
        if "влагоёмкая" in category:
            return "Wax Summit Grip 3"
        else:
            return "Wax Summit Dry 3"


def select_wax_for_ski(ski, temperature, humidity):
    """Подбирает мазь для конкретной пары лыж."""
    hardness_preference = "жёсткая" if ski.get("жёсткость") >= 7 else "мягкая"
    wax = recommend_wax(temperature, humidity)

    if hardness_preference == "жёсткая" and "жёсткая" in wax:
        return wax
    elif hardness_preference == "мягкая" and "мягкая" in wax:
        return wax
    else:
        return f"Ручная доводка {wax}"
