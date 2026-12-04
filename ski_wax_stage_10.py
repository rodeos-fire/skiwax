# === Stage 10: Избранное ===
# Project: SkiWax
from dataclasses import dataclass, field
from typing import List, Set


@dataclass
class Skis:
    model: str
    length: int
    stiffness: int
    sharpen_date: str
    is_favorite: bool = False


class SkisFavorite:
    def __init__(self, skis: List[Skis] = None):
        self.skis: List[Skis] = skis or []
        self._favorite_ids: Set[int] = set()

    def add_favorite(self, skis: Skis) -> None:
        if not any(s.model == skis.model for s in self.skis):
            self.skis.append(skis)
        self._favorite_ids.add(id(skis))

    def remove_favorite(self, skis: Skis) -> None:
        self._favorite_ids.discard(id(skis))

    def is_favorite(self, skis: Skis) -> bool:
        return id(skis) in self._favorite_ids

    def favorite_list(self) -> List[Skis]:
        return [s for s in self.skis if id(s) in self._favorite_ids]

    def clear_favorite(self) -> None:
        self._favorite_ids.clear()


if __name__ == "__main__":
    demo = SkisFavorite()
    ski1 = Skis("Rossignol", 185, 8, "2024-01-15")
    ski2 = Skis("Fischer", 190, 10, "2024-02-20")
    ski3 = Skis("Head", 180, 6, "2024-03-10")
    demo.add_favorite(ski1)
    demo.add_favorite(ski2)
    demo.remove_favorite(ski1)
    print("Избранные:", [s.model for s in demo.favorite_list()])
    print("ski1 избрано:", demo.is_favorite(ski1))
    demo.add_favorite(ski1)
    print("ski1 избрано:", demo.is_favorite(ski1))
