# === Stage 13: История изменений ===
# Project: SkiWax
from datetime import datetime


class SkisChange:
    def __init__(self, field, value, note):
        self.field = field
        self.value = value
        self.note = note
        self.timestamp = datetime.now()

    def to_dict(self):
        return {
            "field": self.field,
            "value": self.value,
            "note": self.note,
            "timestamp": self.timestamp.strftime("%Y-%m-%d %H:%M:%S"),
        }

    def __repr__(self):
        return (
            f"SkisChange(field={self.field!r}, value={self.value!r}, "
            f"note={self.note!r}, timestamp={self.timestamp})"
        )


class SkisHistory:
    def __init__(self, changes=None):
        self.changes = changes if changes is not None else []

    def add(self, field, value, note=""):
        self.changes.append(SkisChange(field, value, note))

    def clear(self):
        self.changes.clear()

    def get_changes(self):
        return list(self.changes)

    def __len__(self):
        return len(self.changes)

    def __repr__(self):
        return f"SkisHistory(changes={len(self.changes)})"


def build_history_from_changes(changes):
    history = SkisHistory()
    for item in changes:
        if isinstance(item, dict):
            history.add(item["field"], item["value"], item.get("note", ""))
        else:
            history.add(item.field, item.value, item.note)
    return history


def format_history(history):
    if not history:
        return "История изменений пуста."
    lines = []
    for change in history.get_changes():
        lines.append(
            f"{change.timestamp} — {change.field} изменён на {change.value}"
            + (f" ({change.note})" if change.note else "")
        )
    return "\n".join(lines)


if __name__ == "__main__":
    demo_history = SkisHistory()
    demo_history.add("model", "Elan Wave 1880", "Замена модели")
    demo_history.add("length", 188, "Длина в см")
    demo_history.add("stiffness", 8, "Жёсткость 1-10")

    print("История изменений:")
    print(format_history(demo_history))
    print()
    print(f"Число изменений: {len(demo_history)}")
    print()
    print("Сериализация:")
    for change in demo_history.get_changes():
        print(change.to_dict())
