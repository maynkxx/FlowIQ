import pandas as pd
import os
from logger import get_logger

logger = get_logger("transform")

RAW_FILE = "data/raw_sales.csv"
PROCESSED_FILE = "data/processed_sales.csv"
CHECKPOINT_FILE = "data/.checkpoint"

def get_last_processed_line():
    if not os.path.exists(CHECKPOINT_FILE):
        return 0
    with open(CHECKPOINT_FILE, "r") as f:
        return int(f.read().strip())


def update_checkpoint(line_number):
    with open(CHECKPOINT_FILE, "w") as f:
        f.write(str(line_number))


def transform_incremental():
    if not os.path.exists(RAW_FILE):
        logger.error("Raw file not found.")
        return

    last_line = get_last_processed_line()
    logger.info(f"Last processed line: {last_line}")

    df = pd.read_csv(RAW_FILE, skiprows=range(1, last_line + 1))

    if df.empty:
        logger.info("No new data to process.")
        return

    logger.info(f"Processing {len(df)} new rows")

    df = df.drop_duplicates()
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df = df.dropna(subset=["timestamp"])
    df["total_amount"] = df["price"] * df["quantity"]
    df = df.fillna(0)

    if os.path.exists(PROCESSED_FILE):
        df.to_csv(PROCESSED_FILE, mode="a", header=False, index=False)
    else:
        df.to_csv(PROCESSED_FILE, index=False)

    new_last_line = last_line + len(df)
    update_checkpoint(new_last_line)

    logger.info(f"Checkpoint updated → {new_last_line}")
    logger.info("Incremental transform completed.")
if __name__ == "__main__":
    transform_incremental()
