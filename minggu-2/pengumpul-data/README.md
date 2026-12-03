# Pengumpul Data Pokémon

Aplikasi CLI berbasis Python untuk mengambil data Pokémon secara otomatis dari [PokéAPI](https://pokeapi.co/), menyimpannya ke dalam format CSV dan JSON, serta menghasilkan laporan statistik dalam format Markdown.

## Fitur

- **Pengambilan Data Otomatis**: Mengambil daftar dan detail Pokémon dari `https://pokeapi.co/api/v2/pokemon/` dengan mekanisme *retry* otomatis (`429`, `500`, `502`, `503`, `504`).
- **Penyimpanan Multi-Format**: Menyimpan data ke file CSV (`UTF-8`) dan JSON di folder `data/`.
- **Laporan Statistik Markdown**: Menghasilkan ringkasan statistik (`total_stats`, rata-rata, nilai tertinggi/terendah, 5 Pokémon teratas, dan distribusi per tipe).
- **CLI Sederhana**: Mendukung argumen `--limit` dan `--sumber`.

## Struktur Proyek

```text
pengumpul-data/
├── api_client.py      # Klien HTTP untuk mengambil data dari PokéAPI
├── main.py            # Entry point CLI
├── models.py          # Dataclass Pokemon & helper konversi data
├── report.py          # Generator laporan statistik Markdown
├── storage.py         # Penyimpanan data ke CSV, JSON, dan Markdown
├── pyproject.toml     # Konfigurasi proyek & pytest
├── data/              # Direktori output hasil ekspor & laporan
└── tests/
    └── test_pokemon.py
```

## Persyaratan

- Python `>= 3.13`
- Paket eksternal: `requests` (dan `pytest` untuk menjalankan pengujian)

## Instalasi

```bash
pip install requests pytest
```

## Cara Penggunaan

Jalankan skrip utama melalui terminal:

```bash
python main.py --limit 20 --sumber pokemon
```

### Argumen CLI

| Argumen | Tipe | Default | Deskripsi |
| :--- | :--- | :--- | :--- |
| `--limit` | `int` | `20` | Jumlah Pokémon yang diambil (harus `> 0`) |
| `--sumber` | `str` | `pokemon` | Sumber data API (`pokemon`) |

### Output

Setiap kali dijalankan, file berikut akan dibuat di direktori `data/` sesuai tanggal hari ini (`YYYY-MM-DD`):

- `data/pokemons_YYYY-MM-DD.csv`
- `data/pokemons_YYYY-MM-DD.json`
- `data/pokemons_YYYY-MM-DD_report.md`

## Pengujian

Jalankan unit test menggunakan `pytest`:

```bash
pytest
```
