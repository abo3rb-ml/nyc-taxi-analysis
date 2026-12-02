import pandas as pd
import matplotlib.pyplot as plt

# 1. Load data
df = pd.read_csv("data/raw/train.csv", usecols=['pickup_datetime'])
df['pickup_datetime'] = pd.to_datetime(df['pickup_datetime'])

# 2. Extract just the date (without the time)
df['date'] = df['pickup_datetime'].dt.date

# 3. Count trips per day
daily_trips = df.groupby('date').size()

# 4. Plot the time series
plt.figure(figsize=(15, 6))
daily_trips.plot(color='blue', linewidth=1.5)
plt.title('Total Daily Taxi Trips in NYC (2016)', fontsize=16)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Number of Trips', fontsize=12)
plt.grid(True, alpha=0.3)

# 5. Save the plot
plt.tight_layout()
plt.savefig('nyc_daily_trips_trend.png')
plt.show()

# 6. Find the Top 5 lowest days (to see the drops clearly)
print("=== Top 5 Days with the LOWEST Trips ===")
print(daily_trips.nsmallest(5))