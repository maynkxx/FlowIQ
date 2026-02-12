import pandas as pd
import os
from logger import get_logger
logger = get_logger("load")

PROCESSED_FILE = "data/processed_sales.csv"
OUTPUT_DIR = "data/sales_partitioned"


def load_partitioned():
    if not os.path.exists(PROCESSED_FILE):
        logger.error("Processed file not found. Run transform.py first.")
        return

    df = pd.read_csv(PROCESSED_FILE)
    logger.info(f"Loaded {len(df)} processed rows")

    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    df["year"] = df["timestamp"].dt.year
    df["month"] = df["timestamp"].dt.month
    df["day"] = df["timestamp"].dt.day

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df.to_parquet(
        OUTPUT_DIR,
        partition_cols=["year", "month", "day"],
        index=False
    )

    logger.info(f"Data stored in partitioned Parquet → {OUTPUT_DIR}")


if __name__ == "__main__":
    load_partitioned()
