import logging
from datetime import date

from api_client import fetch_pokemon
from models import Pokemon
from storage import save_report_to_md

logger = logging.getLogger(__name__)

def generate_report(pokemons: list[Pokemon]):
    if not pokemons:
        logger.warning("Data Pokémon kosong, laporan tidak dibuat.")
        return
    scores = [pokemon.total_stats for pokemon in pokemons]
    rata_rata = sum(scores) / len(scores)
    terkuat = max(pokemons, key=lambda p: p.total_stats)
    terlemah = min(pokemons, key=lambda p: p.total_stats)
    top_5 = sorted(pokemons, key=lambda p: p.total_stats, reverse=True)[:5]

    type_counts: dict[str, int] = {}
    for pokemon in pokemons:
        for t in pokemon.types:
            type_counts[t] = type_counts.get(t, 0) + 1

    today = date.today().isoformat()
    lines = [
        f"# Laporan Data Pokémon ({today})",
        "",
        "## Ringkasan Statistik (Total Stats)",
        f"- **Total Data:** {len(pokemons)} Pokémon",
        f"- **Rata-rata Total Stats:** {rata_rata:.2f}",
        f"- **Stat Tertinggi (Max):** {terkuat.total_stats} ({terkuat.name})",
        f"- **Stat Terendah (Min):** {terlemah.total_stats} ({terlemah.name})",
        "",
        "## 5 Pokémon Teratas (Berdasarkan Total Stats)",
        "| Peringkat | ID | Nama | Tipe | Total Stats |",
        "| :--- | :---: | :--- | :--- | :---: |",
    ]

    for i, p in enumerate(top_5, start=1):
        tipe_str = ", ".join(p.types)
        lines.append(f"| {i} | #{p.id} | {p.name} | {tipe_str} | {p.total_stats} |")

    lines.extend(
        [
            "",
            "## Jumlah Pokémon per Kategori Tipe",
            "| Tipe | Jumlah |",
            "| :--- | :---: |",
        ]
    )

    for tipe, jumlah in sorted(
        type_counts.items(), key=lambda item: item[1], reverse=True
    ):
        lines.append(f"| {tipe} | {jumlah} |")

    report_content = "\n".join(lines)
    logger.info(f"Menyusun laporan statistik untuk {len(pokemons)} Pokémon")
    save_report_to_md(report=report_content)


if __name__ == "__main__":
    pokemons = fetch_pokemon(LIMIT=20)
    generate_report(pokemons)
