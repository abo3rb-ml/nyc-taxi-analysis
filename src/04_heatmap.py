import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load data (only datetime column for speed)
df = pd.read_csv("data/raw/train.csv", usecols=['pickup_datetime'])
df['pickup_datetime'] = pd.to_datetime(df['pickup_datetime'])

# 2. Extract features
df['hour'] = df['pickup_datetime'].dt.hour
df['day_of_week'] = df['pickup_datetime'].dt.day_name()

# 3. Define the correct order for days (Monday to Sunday)
days_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
df['day_of_week'] = pd.Categorical(df['day_of_week'], categories=days_order, ordered=True)

# 4. Create a pivot table (Rows = Days, Columns = Hours, Values = Count of trips)
# This counts how many trips happened on each day at each hour
pivot_df = df.groupby(['day_of_week', 'hour'], observed=False).size().unstack()

# 5. Plot the Heatmap
plt.figure(figsize=(14, 6))
sns.heatmap(pivot_df, cmap='YlOrRd', linewidths=0.5)
plt.title('NYC Taxi Demand: Hour vs Day of Week', fontsize=16)
plt.xlabel('Hour of the Day (0-23)', fontsize=12)
plt.ylabel('Day of the Week', fontsize=12)

# Save the plot as an image
plt.tight_layout()
plt.savefig('nyc_taxi_heatmap.png')
plt.show()

print("Heatmap saved as nyc_taxi_heatmap.png")