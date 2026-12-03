from models import Pokemon


def test_from_api_dict():
    api_data = {
        "id": 25,
        "name": "pikachu",
        "height": 4,
        "weight": 60,
        "base_experience": None,
        "types": [{"type": {"name": "electric"}}],
        "stats": [
            {"stat": {"name": "hp"}, "base_stat": 35},
            {"stat": {"name": "attack"}, "base_stat": 55},
            {"stat": {"name": "defense"}, "base_stat": 40},
            {"stat": {"name": "speed"}, "base_stat": 90},
        ],
    }

    pokemon = Pokemon.from_api_dict(api_data)

    assert pokemon.id == 25
    assert pokemon.name == "pikachu"
    assert pokemon.base_experience == 0
    assert pokemon.types == ["electric"]
    assert pokemon.stats == [35, 55, 40, 90]
    assert pokemon.hp == 35
    assert pokemon.attack == 55
    assert pokemon.defense == 40
    assert pokemon.speed == 90


def test_to_csv_dict():
    pokemon = Pokemon(
        id=1,
        name="bulbasaur",
        height=7,
        weight=69,
        base_experience=64,
        types=["grass", "poison"],
        stats=[45, 49, 49, 45],
        hp=45,
        attack=49,
        defense=49,
        speed=45,
    )

    csv_dict = pokemon.to_csv_dict()

    assert csv_dict["types"] == "grass|poison"
    assert csv_dict["stats"] == "45|49|49|45"


def test_total_stats():
    pokemon = Pokemon(
        id=4,
        name="charmander",
        height=6,
        weight=85,
        base_experience=62,
        types=["fire"],
        stats=[39, 52, 43, 65],
        hp=39,
        attack=52,
        defense=43,
        speed=65,
    )

    assert pokemon.total_stats == 199
