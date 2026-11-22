# === Stage 5: Связи между сущностями ===
# Project: SkiWax
from datetime import date


class Ski:
    def __init__(self, model, length, stiffness, sharpened):
        self.model = model
        self.length = length
        self.stiffness = stiffness
        self.sharpened = sharpened
        self.waxes = []


class Wax:
    def __init__(self, name, temperature_min, temperature_max,
                 hardness, ski):
        self.name = name
        self.temperature_min = temperature_min
        self.temperature_max = temperature_max
        self.hardness = hardness
        self.ski = ski


def get_waxes_for_ski(ski):
    suitable = []
    for wax in ski.waxes:
        if wax.ski is ski:
            suitable.append(wax)
    return suitable


def get_waxes_for_ski_by_model(ski, waxes_by_model):
    suitable = []
    for wax in waxes_by_model.values():
        for candidate in wax:
            if candidate.ski is ski:
                suitable.append(candidate)
    return suitable


def find_ski_by_model(ski):
    for candidate in ski.waxes:
        if candidate.ski is ski:
            return candidate
    return None


def assert_ski_wax_integrity(ski):
    for wax in ski.waxes:
        assert wax.ski is ski, \
            f"Связь нарушена: маза {wax.name} не относится к лыжам {ski.model}"
    return True


def print_waxes_for_ski(ski):
    suitable = get_waxes_for_ski(ski)
    if not suitable:
        print(f"Никаких мазей для лыж {ski.model} не найдено")
        return
    print(f"Мази для лыж {ski.model}:")
    for wax in suitable:
        print(f"  {wax.name}: {wax.temperature_min}-{wax.temperature_max} "
              f"градусов, жёсткость {wax.hardness}")
