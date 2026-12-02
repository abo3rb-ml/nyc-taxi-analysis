import pandas as pd
import time

# Start timer
t0 = time.time()

# Load the dataset
df = pd.read_csv("data/raw/train.csv")

# End timer
t1 = time.time()

print(f"Read time: {t1 - t0:.2f} seconds")
print(f"Number of rows: {len(df):,}")
print(f"Number of columns: {df.shape[1]}")
print(f"Total memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
print("\nMemory usage per column (in MB):")
print(df.memory_usage(deep=True).sort_values(ascending=False) / 1024**2)
print("\nData types:")
print(df.dtypes)