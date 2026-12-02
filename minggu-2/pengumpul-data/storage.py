import csv
import json
import logging
from dataclasses import asdict, fields
from datetime import date
from pathlib import Path

from models import Pokemon

logger = logging.getLogger(__name__)


def save_to_csv(pokemons: list[Pokemon], filename: str | None = None):
    Path("data").mkdir(parents=True, exist_ok=True)
    filename = filename or f"pokemons_{date.today().isoformat()}.csv"
    with open(f"data/{filename}", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=[f.name for f in fields(Pokemon)])
        writer.writeheader()
        writer.writerows(pokemon.to_csv_dict() for pokemon in pokemons)
    logger.info(f"Data CSV disimpan ke data/{filename} ({len(pokemons)} baris)")

def save_to_json(pokemons: list[Pokemon], filename: str | None = None):
    Path("data").mkdir(parents=True, exist_ok=True)
    filename = filename or f"pokemons_{date.today().isoformat()}.json"
    with open(f"data/{filename}", "w", encoding="utf-8") as f:
        json.dump([asdict(pokemon) for pokemon in pokemons], f, indent=4)
    logger.info(f"Data JSON disimpan ke data/{filename} ({len(pokemons)} item)")


def save_report_to_md(report: str, filename: str | None = None):
    Path("data").mkdir(parents=True, exist_ok=True)
    filename = filename or f"pokemons_{date.today().isoformat()}_report.md"
    with open(f"data/{filename}", "w", encoding="utf-8") as f:
        f.write(report)
    logger.info(f"Laporan Markdown disimpan ke data/{filename}")
