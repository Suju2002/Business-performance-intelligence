import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

files = list(DATA_DIR.glob("*.csv"))

print(f"Found {len(files)} CSV files:\n")

for file in files:
    df = pd.read_csv(file)
    print(f"{file.name}: {df.shape[0]} rows, {df.shape[1]} columns")