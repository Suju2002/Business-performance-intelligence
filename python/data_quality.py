
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

print("=" * 60)
print("DATA QUALITY AUDIT")
print("=" * 60)

for file in sorted(DATA_DIR.glob("*.csv")):
    df = pd.read_csv(file)

    print(f"\nFILE: {file.name}")
    print("-" * 45)
    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(f"Duplicate complete rows: {df.duplicated().sum():,}")

    missing = df.isnull().sum()
    missing = missing[missing > 0]

    if missing.empty:
        print("Missing values: None")
    else:
        print("Missing values:")
        for column, count in missing.items():
            percentage = count / len(df) * 100
            print(f"  {column}: {count:,} ({percentage:.2f}%)")

    print("\nPotential duplicate IDs:")
    id_columns = [
        col for col in df.columns
        if col.endswith("_id") and col != "customer_unique_id"
    ]

    found_id = False

    for column in id_columns:
        duplicates = df[column].duplicated().sum()

        if duplicates > 0:
            print(f"  {column}: {duplicates:,} repeated values")
            found_id = True

    if not found_id:
        print("  No repeated ID values found in ID columns.")

print("\n" + "=" * 60)
print("AUDIT COMPLETED")
print("=" * 60)

