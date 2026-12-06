# === Stage 11: Статусы записей ===
# Project: SkiWax
from enum import Enum


class SkiLifecycleStatus(Enum):
    NEW = "new"
    IN_STOCK = "in_stock"
    RENTED = "rented"
    SHARPENED = "sharpened"
    WAXED = "waxed"
    DAMAGED = "damaged"
    RETIRED = "retired"


class SkiTransitionTable:
    def __init__(self, statuses):
        self._statuses = list(statuses)
        self._allowed = set()
        for i in range(len(self._statuses)):
            for j in range(len(self._statuses)):
                if i == j:
                    continue
                self._allowed.add((self._statuses[i], self._statuses[j]))

    def is_allowed(self, from_status, to_status):
        return (from_status, to_status) in self._allowed

    def allowed_targets(self, from_status):
        return [s for s in self._statuses if self.is_allowed(from_status, s)]

    def transitions(self):
        return sorted(self._allowed)
