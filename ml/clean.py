import pandas as pd
from pathlib import Path

IN = Path("datasets/raw/anime-standalone.csv")
OUT = Path("datasets/processed/anime-clean.csv")

EXCLUDED = ["Hentai"]

def clean_data():
    anime = pd.read_csv(IN)
    print(f"Original anime count: {len(anime)}")

    for column in anime.select_dtypes(include=["object", "string"]).columns:
        anime[column] = anime[column].str.strip()

    if "id" in anime.columns:
        anime = anime.drop_duplicates(subset=["id"])

    excluded_genre = "|".join(EXCLUDED)

    if EXCLUDED:
        anime = anime[~anime["genres"].str.contains(excluded_genre, case=False, na=False, regex=True)].copy()


    OUT.parent.mkdir(parents=True, exist_ok=True)
    anime.to_csv(OUT, index=False)

    print(f"Animes: {len(anime)}")


if __name__ == "__main__":
    clean_data()