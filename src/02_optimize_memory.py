import pandas as pd
import time

# Start timer
t0 = time.time()

# Load the dataset
df = pd.read_csv("data/raw/train.csv")

# 1. Convert datetime strings to actual datetime objects
df['pickup_datetime'] = pd.to_datetime(df['pickup_datetime'])
df['dropoff_datetime'] = pd.to_datetime(df['dropoff_datetime'])

# 2. Convert float64 to float32 (coordinates)
cols_float = ['pickup_longitude', 'pickup_latitude', 'dropoff_longitude', 'dropoff_latitude']
for col in cols_float:
    df[col] = df[col].astype('float32')

# 3. Convert int64 to int8 (for small numbers)
df['vendor_id'] = df['vendor_id'].astype('int8')
df['passenger_count'] = df['passenger_count'].astype('int8')

# 4. Convert string flag to category (only 'Y' and 'N')
df['store_and_fwd_flag'] = df['store_and_fwd_flag'].astype('category')

# End timer
t1 = time.time()

print(f"Optimization time: {t1 - t0:.2f} seconds")
print(f"New total memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
print("\nNew memory usage per column (in MB):")
print(df.memory_usage(deep=True).sort_values(ascending=False) / 1024**2)
print("\nNew data types:")
print(df.dtypes)