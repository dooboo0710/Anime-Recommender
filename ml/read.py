import pandas as pd

anime = pd.read_csv("datasets/raw//anime-standalone.csv")

print("\n=== DATASET ===")
print(f"Total anime: {anime.shape[0]}")
print(f"Total columns: {anime.shape[1]}")

print("\n=== SAMPLE ===")
print(anime.head(2).to_string())

print("\n=== COLUMN NAMES ===")
print(anime.columns.tolist())

print("\n=== DUPLICATES ===")
print("Duplicates:", anime.duplicated().sum())