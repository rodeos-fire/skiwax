# === Stage 14: Просмотр истории ===
# Project: SkiWax
def render_wax_history(ski):
    """Формирует компактную строку с историей записи «лыжи»."""
    lines = []
    lines.append("Модель: {}".format(ski.model))
    lines.append("Длина: {} см".format(ski.length))
    lines.append("Жёсткость: {}".format(ski.stiffness))
    lines.append("Заточка: {}".format(ski.last_sharpen))
    lines.append("Мазь: {}".format(ski.wax))
    lines.append("Температура: {} C".format(ski.temperature))
    return "\n".join(lines)


class Ski:
    def __init__(self, model, length, stiffness, last_sharpen=None, wax=None, temperature=None):
        self.model = model
        self.length = length
        self.stiffness = stiffness
        self.last_sharpen = last_sharpen
        self.wax = wax
        self.temperature = temperature


demo = Ski("Fischer RS 98", 185, "средняя", "2024-01-15", "K7", "-4")
print(render_wax_history(demo))
