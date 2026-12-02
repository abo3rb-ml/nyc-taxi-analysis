import pandas as pd
import time

# Load and optimize (we do it fast here since we know it works)
df = pd.read_csv("data/raw/train.csv", usecols=['pickup_datetime']) # We only need this column for now to save even more memory!
df['pickup_datetime'] = pd.to_datetime(df['pickup_datetime'])

# Extract features
df['pickup_hour'] = df['pickup_datetime'].dt.hour
df['pickup_day'] = df['pickup_datetime'].dt.day_name()

print("=== Top 5 Busiest Hours ===")
# value_counts() counts how many times each hour appears, then we take the top 5
print(df['pickup_hour'].value_counts().head(5))

print("\n=== Top 5 Busiest Days ===")
print(df['pickup_day'].value_counts().head(5))