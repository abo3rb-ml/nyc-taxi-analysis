# NYC Taxi Analysis

Analyzing NYC taxi trip data to identify peak demand hours and help taxi companies allocate drivers more efficiently.

## Data
- **Source:** [Kaggle NYC Taxi Trip Duration](https://www.kaggle.com/c/nyc-taxi-trip-duration/data)
- **Files:** `data/raw/train.csv` (ignored by `.gitignore` — download it directly from Kaggle)

## Project Plan
Details about the problem statement, success metrics, and expected results can be found in [`plan.md`](plan.md).

## Project Structure
- `data/raw/` : Raw dataset (not tracked by git)
- `src/` : Python scripts for data processing and analysis
  - `01_load_and_inspect.py`: Load data and check initial memory.
  - `02_optimize_memory.py`: Optimize data types to reduce memory usage.
  - `03_time_features.py`: Extract hour and day features.
  - `04_heatmap.py`: Generate the heatmap for peak demand.
  - `05_daily_trips_trend.py`: Analyze daily trips to find anomalies.
- `plan.md` : Project goals and metrics
- `lessons.md` : Key takeaways and mistakes

## Visualizations

### 1. Hourly Demand by Day of Week
![NYC Taxi Demand Heatmap](nyc_taxi_heatmap.png)
*(Shows peak hours and busiest days - NYC is a night city!)*

### 2. Daily Trip Trends (2016)
![NYC Daily Trips Trend](nyc_daily_trips_trend.png)
*(Highlights the massive drop in trips during the Jan 2016 blizzard)*

## Getting Started
1. Clone the repository:
   ```bash
   git clone https://github.com/mahmoudaboarrab/nyc-taxi-analysis.git
   cd nyc-taxi-analysis