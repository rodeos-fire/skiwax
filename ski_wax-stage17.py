# === Stage 17: Скользящее среднее ===
# Project: SkiWax
from collections import deque


class SkiWaxSession:
    """Связывает числовой показатель лыж с историей его значений.

    Модуль самодостаточен: работает только со стандартной библиотекой
    и не ссылается на остальной код проекта.
    """

    def __init__(self, ski_id, indicator):
        self.ski_id = ski_id
        self.indicator = indicator
        self.history = deque(maxlen=10)

    def record(self, value):
        self.history.append(value)
        return self.mean()

    def mean(self, window=None):
        if window is None:
            return self._simple_mean()
        if window > 0:
            return self._moving_mean(window)
        raise ValueError("окно скользящего среднего должно быть положительным")

    def _simple_mean(self):
        if not self.history:
            return None
        return sum(self.history) / len(self.history)

    def _moving_mean(self, window):
        if len(self.history) < window:
            return None
        tail = deque(self.history)[-window:]
        return sum(tail) / window


def build_sessions(ski_data):
    """Фабрика сессий для списка записей лыж с числовым показателем.

    Каждая запись должна содержать ski_id и числовой индикатор.
    """
    sessions = {}
    for ski in ski_data:
        ski_id = ski["ski_id"]
        if ski_id not in sessions:
            sessions[ski_id] = SkiWaxSession(ski_id, ski.get("indicator"))
    return sessions


def add_reading(ski_id, value, window=3):
    """Добавить новое измерение показателя и вернуть скользящее среднее.

    Окно по умолчанию три последних измерения.
    """
    session = SkiWaxSession(ski_id, "temperature")
    return session.record(value)


def peak_average(ski_data, window=3):
    """Найти лыжу с максимальным скользящим средним по индикатору.

    Возвращает пару (ski_id, значение) лыжи с лучшим показателем.
    """
    best = None
    for ski in ski_data:
        session = SkiWaxSession(ski["ski_id"], ski.get("indicator"))
        for value in ski.get("readings", []):
            session.record(value)
        average = session.mean(window)
        if average is not None and (best is None or average > best[1]):
            best = (ski["ski_id"], average)
    return best
