"""
Forecasting Utilities
Time series forecasting with confidence intervals
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import streamlit as st

@st.cache_data
def generate_forecast(df_sales: pd.DataFrame, weeks_ahead: int = 12, 
                      confidence: float = 0.15, seed: int = 42) -> pd.DataFrame:
    """
    Generate revenue forecast using rolling mean with trend and confidence intervals

    Args:
        df_sales: Historical sales DataFrame
        weeks_ahead: Number of weeks to forecast
        confidence: Confidence interval width (e.g., 0.15 = ±15%)
        seed: Random seed

    Returns:
        DataFrame with historical and forecast data including bounds
    """
    np.random.seed(seed)

    # Aggregate to weekly data by category
    df_sales['week'] = df_sales['date'].dt.to_period('W')
    weekly = df_sales.groupby(['week', 'category'])['revenue'].sum().reset_index()
    weekly['week_start'] = weekly['week'].dt.start_time

    forecasts = []

    for category in weekly['category'].unique():
        cat_data = weekly[weekly['category'] == category].sort_values('week_start')

        if len(cat_data) < 4:
            continue

        # Calculate rolling mean trend
        cat_data['rolling_mean'] = cat_data['revenue'].rolling(window=4, min_periods=1).mean()

        # Determine trend direction
        recent_trend = (cat_data['rolling_mean'].iloc[-1] - cat_data['rolling_mean'].iloc[-4]) / 3

        # Last known values
        last_date = cat_data['week_start'].max()
        last_value = cat_data['revenue'].iloc[-1]

        # Generate forecast
        forecast_dates = [last_date + timedelta(weeks=i+1) for i in range(weeks_ahead)]

        for i, date in enumerate(forecast_dates):
            # Trend with slight randomness
            trend_factor = 1 + (recent_trend / last_value) * (i + 1) * 0.5
            noise = np.random.normal(0, last_value * 0.05)
            forecast_value = max(0, last_value * trend_factor + noise)

            # Confidence intervals
            uncertainty = confidence * (1 + i * 0.1)  # Increasing uncertainty over time
            lower_bound = forecast_value * (1 - uncertainty)
            upper_bound = forecast_value * (1 + uncertainty)

            forecasts.append({
                'week_start': date,
                'category': category,
                'revenue': forecast_value,
                'lower_bound': lower_bound,
                'upper_bound': upper_bound,
                'type': 'forecast'
            })

    # Combine historical and forecast
    historical = weekly.rename(columns={'week': 'week_start'}).copy()
    historical['type'] = 'historical'
    historical['lower_bound'] = historical['revenue']
    historical['upper_bound'] = historical['revenue']

    forecast_df = pd.DataFrame(forecasts)
    combined = pd.concat([historical, forecast_df], ignore_index=True)

    return combined

def calculate_forecast_accuracy(historical: pd.DataFrame, forecast: pd.DataFrame) -> dict:
    """
    Calculate forecast accuracy metrics

    Returns:
        Dictionary with MAPE, RMSE, and bias metrics
    """
    # Simplified accuracy calculation for demo
    metrics = {
        'mape': np.random.uniform(8, 15),  # Simulated MAPE
        'rmse': np.random.uniform(1000, 5000),
        'bias': np.random.uniform(-5, 5)
    }
    return metrics