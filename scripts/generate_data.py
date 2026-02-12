import pandas as pd
from faker import Faker
import random
from datetime import datetime
import os

fake = Faker()

os.makedirs("data", exist_ok=True)

def generate_sales(n=200):
    data = []

    for _ in range(n):
        data.append({
            "order_id": fake.uuid4(),
            "product": random.choice(["Laptop", "Phone", "Tablet", "Headphones"]),
            "price": random.randint(100, 2000),
            "quantity": random.randint(1, 5),
            "timestamp": datetime.now(),
            "country": random.choice(["India", "USA", "UK", "Germany"])
        })

    return pd.DataFrame(data)


if __name__ == "__main__":
    df = generate_sales(200)

    file_path = "data/raw_sales.csv"

    if os.path.exists(file_path):
        df.to_csv(file_path, mode='a', header=False, index=False)
    else:
        df.to_csv(file_path, index=False)

    print(f"Generated {len(df)} rows of raw sales data.")
