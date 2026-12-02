**NYC Taxi – Project Plan**

**1. Problem**
I want to identify the hours of the day and the days of the year with the highest trip density (demand volume), so I can tell the company to put more drivers on the road at those times and fewer at others.

**2. Metrics**
- A heatmap (hour × day of week) showing trip density, to identify the highest-intensity cells.
- A daily time-series plot of trip counts to find days with sharp drops (e.g., holidays).

**3. Hypothesis**
I expect peak hours to be in the morning (7–9 AM) and in the afternoon/evening (4–7 PM), since these are the commute times to and from work.

**4. Questions I Want to Answer**
- Why is this the busiest time of the day? Understanding the cause means that even if conditions change, we can predict the best times without re-analyzing the data.
- Why is this the busiest time of the year? Same reasoning as for the day.
- Are there hours/days with a sharp drop in the number of trips? Which days see a recurring drop (e.g., Christmas or New Year's)?

**5. Data**
Source: Kaggle – NYC Taxi Trip Duration
- `train.csv`: 1,458,644 rows, 11 columns, includes `trip_duration`.
- `test.csv`: 625,134 rows, does not include `trip_duration` (will not be used in the peak-time analysis).
- `sample_submission.csv`: submission template only.