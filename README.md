# Flight Price Prediction

Predicts Indian domestic flight fares using machine learning.

**Live app:** add your Render link here

## Dataset
300,153 bookings from EaseMyTrip:
https://www.kaggle.com/datasets/shubhambathwal/flight-price-prediction

## Models compared
| Model | R2 |
|---|---|
| Linear Regression | 0.911 |
| Decision Tree (tuned) | 0.983 |
| Random Forest (default) | 0.985 |

The deployed app uses a smaller Random Forest to fit free hosting limits.

## Tech stack
Python, pandas, scikit-learn, Optuna, Streamlit, Render
