# Lessons Learned - NYC Taxi Analysis

## 💡 Things I Learned

1. **Memory Optimization (Downcasting):**
   I learned how to drastically reduce memory usage without losing critical information. Converting `datetime` strings to actual `datetime` objects saved the most memory, as strings consume a lot of space. Also, downcasting numeric types (e.g., `float64` to `float32` saved about 50%, and `int64` to `int8`) significantly reduced the overall footprint.

2. **Extracting Features from Time:**
   I learned how to extract meaningful features (like Hour and Day of the week) from a single `datetime` column to analyze demand patterns effectively.

3. **Understanding Data Beyond Assumptions (NYC is a Night City):**
   My initial assumption was that taxi demand would peak in the morning (7-9 AM) due to people commuting to work. However, the data revealed the opposite. NYC is a "night city" - demand peaks in the evening and late night (6 PM - 10 PM) for leisure, dining, and entertainment. Weekends (Friday and Saturday) are also much busier than regular weekdays.

4. **Discovering Anomalies and Connecting to Reality:**
   I learned how to spot sudden drops in data and investigate the real-world causes. By analyzing the daily trend, I discovered a massive drop in trips on **Jan 23, 2016**. After research, I realized a historic snowstorm hit NYC. The number of trips fell from the normal average of ~8,000 to just **1,648** trips. The impact continued on Jan 24 (3,383 trips) and Jan 25 (6,084 trips). This proved how external factors like weather heavily impact data.

## ❌ A Mistake I Made

**Relying on assumptions without cultural context:**
I predicted that peak hours would be 7-9 AM. The reality was completely different. This mistake taught me that predictions must be based on a logical analysis of the specific environment, not just general assumptions. I didn't consider that NYC is a city with a massive nightlife and tourism industry.

## 🎤 Potential Interview Questions

**Q1: Why did you downcast `float64` to `float32`, and what is the trade-off?**
*   **Answer Idea:** Downcasting from `float64` to `float32` cuts the memory usage in half. The trade-off is a slight loss in precision. However, for GPS coordinates (longitude and latitude), `float32` provides more than enough precision for this type of analysis, making it a highly effective optimization.

**Q2: You noticed a massive drop in taxi trips in Jan 2016. How would you investigate this anomaly in a real-world scenario?**
*   **Answer Idea:** I would investigate external factors by cross-referencing the dates with real-world events. I would check weather data (like the 2016 blizzard), public holidays, or potential system outages. In this project, I realized the drop was due to a historic snowstorm that paralyzed the city, proving that data doesn't exist in a vacuum.
