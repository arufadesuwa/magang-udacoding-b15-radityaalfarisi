import logging

import requests
from models import Pokemon
from requests.adapters import HTTPAdapter
from urllib3 import Retry

logger = logging.getLogger(__name__)

retry = Retry(
    total=3,
    status_forcelist=[429, 500, 502, 503, 504],
    backoff_factor=1,
    allowed_methods=["GET"],
)


def fetch_pokemon(LIMIT=20) -> list[Pokemon]:
    BASE_URL = "https://pokeapi.co/api/v2/pokemon/"
    next_url: str | None = BASE_URL
    pokemons: list[Pokemon] = []
    url_pokemon = []

    adapter = HTTPAdapter(pool_connections=10, pool_maxsize=10, max_retries=retry)

    with requests.Session() as session:
        session.mount("https://", adapter)
        while next_url and len(url_pokemon) < LIMIT:
            logger.info(f"fetching {next_url}")
            try:
                results = session.get(next_url, timeout=(5, 20))
                results.raise_for_status()
                data = results.json()
            except requests.RequestException as e:
                logger.error(f"failed fetch {next_url}: {e}")
                break
            for pokemon in data["results"]:
                url_pokemon.append(pokemon["url"])
            next_url = data["next"]

        logger.info(f"Berhasil mengumpulkan {len(url_pokemon)} url pokemon!")
        url_pokemon = url_pokemon[:LIMIT]

        for idx, url in enumerate(url_pokemon, start=1):
            if idx % 20 == 0 or idx == len(url_pokemon):
                logger.info(f'Berhasil menangkap {idx}/{len(url_pokemon)} pokemon')
            try:
                response = session.get(url, timeout=10)
                response.raise_for_status()
                pokemon = Pokemon.from_api_dict(response.json())
                pokemons.append(pokemon)
            except requests.RequestException as e:
                logger.warning(f"skip {url}: {e}")
                continue

    return pokemons
