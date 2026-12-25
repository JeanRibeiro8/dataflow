
import pandas as pd
from pathlib import Path


EXPECTED_COLUMNS = [
    "transaction_id",
    "transaction_date",
    "customer_id",
    "category",
    "product_name",
    "quantity",
    "unit_price",
    "total_amount",
    "payment_method",
]


def import_csv(file_path: str) -> pd.DataFrame:
   #path() Works with file paths.
    path = Path(file_path)

    if not path.exists():
        #If the file does not exist, stop execution and report that it was not found.
        raise FileNotFoundError(f"File not found: {file_path}")

    df = pd.read_csv(path)

    missing_columns = [
        column for column in EXPECTED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    return df
