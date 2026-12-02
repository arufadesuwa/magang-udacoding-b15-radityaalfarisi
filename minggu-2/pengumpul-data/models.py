from dataclasses import asdict, dataclass


@dataclass
class Pokemon:
    id: int
    name: str
    height: int
    weight: int
    base_experience: int
    types: list[str]
    stats: list[int]
    hp: int
    attack: int
    defense: int
    speed: int

    @classmethod
    def from_api_dict(cls, data: dict):
        types = [t["type"]["name"] for t in data["types"]]
        stats = [s["base_stat"] for s in data["stats"]]
        stats_map = {s["stat"]["name"]: s["base_stat"] for s in data["stats"]}

        return cls(
            data["id"],
            data["name"],
            data["height"],
            data["weight"],
            data["base_experience"] or 0,
            types,
            stats,
            stats_map.get("hp", 0),
            stats_map.get("attack", 0),
            stats_map.get("defense", 0),
            stats_map.get("speed", 0),
        )

    def to_csv_dict(self):
        data = asdict(self)
        data["types"] = "|".join(self.types)
        data["stats"] = "|".join(str(s) for s in self.stats)
        return data

    @property
    def total_stats(self):
        return sum(self.stats)
