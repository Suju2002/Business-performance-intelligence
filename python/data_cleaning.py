
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")
OUTPUT_DIR = Path("data/processed/cleaned")
REPORT_DIR = Path("reports")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

files = list(DATA_DIR.glob("*.csv"))

if not files:
    raise FileNotFoundError("No CSV files found in data/raw.")

summary = []

print("=" * 60)
print("DATA CLEANING AND QUALITY REPORT")
print("=" * 60)

for file in files:

    print(f"\nProcessing: {file.name}")

    df = pd.read_csv(file)

    original_rows = len(df)
    original_columns = len(df.columns)

    # Standardise column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Remove exact duplicate rows
    duplicates_removed = int(df.duplicated().sum())
    df = df.drop_duplicates()

    # Correct invalid zero product weights
    zero_weights_corrected = 0

    if "product_weight_g" in df.columns:
        zero_weights_corrected = int(
            (df["product_weight_g"] == 0).sum()
        )

        df.loc[
            df["product_weight_g"] == 0,
            "product_weight_g"
        ] = pd.NA

    # Calculate missing values after cleaning
    missing_values = int(df.isnull().sum().sum())

    # Save cleaned dataset
    output_file = OUTPUT_DIR / file.name
    df.to_csv(output_file, index=False)

    summary.append({
        "dataset": file.name,
        "original_rows": original_rows,
        "final_rows": len(df),
        "duplicates_removed": duplicates_removed,
        "zero_weights_corrected": zero_weights_corrected,
        "missing_values_after_cleaning": missing_values
    })

    print(f"Original rows: {original_rows}")
    print(f"Final rows: {len(df)}")
    print(f"Duplicates removed: {duplicates_removed}")
    print(f"Zero weights corrected: {zero_weights_corrected}")
    print(f"Missing values: {missing_values}")
    print(f"Saved: {output_file}")

# Save cleaning summary
report = pd.DataFrame(summary)

report_file = REPORT_DIR / "data_cleaning_summary.csv"
report.to_csv(report_file, index=False)

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED")
print("=" * 60)

print(report.to_string(index=False))
print(f"\nCleaning report saved to: {report_file}")
