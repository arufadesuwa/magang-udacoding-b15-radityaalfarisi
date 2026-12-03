import argparse
import logging

import report
import storage
from api_client import fetch_pokemon

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(description="Pengumpul Data Pokemon Otomatis")

    parser.add_argument(
        "--limit",
        type=int,
        default=20,
        help="jum1lah pokemon yang diambil (default: 20)",
    )

    parser.add_argument(
        "--sumber",
        type=str,
        default="pokemon",
        choices=["pokemon"],
        help="Sumber data API yang akan diambil (default: pokemon)",
    )

    args = parser.parse_args()

    if args.limit <= 0:
        parser.error("LIMIT harus lebih dari 0")

    logger.info(f'mulai fetching pokemon {args.sumber=} {args.limit=}')

    pokemons = fetch_pokemon(LIMIT=args.limit)

    if pokemons == 0:
        logger.warning("Tidak ada data pokemon yang berhasil diambil, proses dibatalkan")

    storage.save_to_csv(pokemons)
    storage.save_to_json(pokemons)
    report.generate_report(pokemons)


if __name__ == "__main__":
    main()
