# === Stage 6: Сортировка записей ===
# Project: SkiWax
from datetime import datetime

def parse_date(value):
    if isinstance(value, datetime):
        return value
    return datetime.strptime(value, "%Y-%m-%d")

def sort_skis_by_model(records, reverse=False):
    return sorted(records, key=lambda ski: ski["model"], reverse=reverse)

def sort_skis_by_creation(records, reverse=False):
    return sorted(
        records,
        key=lambda ski: parse_date(ski.get("date_created", ski.get("date_sharpening", ""))),
        reverse=reverse,
    )

def sort_skis(records, field, reverse=False):
    if field == "model":
        return sort_skis_by_model(records, reverse)
    if field == "creation" or field == "date_created" or field == "date_sharpening":
        return sort_skis_by_creation(records, reverse)
    raise ValueError(f"Неподдерживаемое поле для сортировки лыж: {field}")
