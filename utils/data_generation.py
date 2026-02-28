"""
Data Generation Utilities
Handles synthetic data creation for sales and user analytics
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import streamlit as st

@st.cache_data
def generate_sales_data(n_days: int = 365, seed: int = 42) -> pd.DataFrame:
    """
    Generate synthetic sales data with trend, seasonality, and noise

    Args:
        n_days: Number of days of data to generate
        seed: Random seed for reproducibility

    Returns:
        DataFrame with columns: date, revenue, units, category, region, profit
    """
    np.random.seed(seed)

    # Generate date range
    end_date = datetime.now()
    start_date = end_date - timedelta(days=n_days)
    dates = pd.date_range(start=start_date, end=end_date, freq='D')

    # Categories and regions
    categories = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books']
    regions = ['North America', 'Europe', 'Asia Pacific', 'Latin America']

    # Generate base data
    data = []
    for date in dates:
        for category in categories:
            for region in regions:
                # Seasonality factor (higher in Q4)
                month = date.month
                seasonality = 1.0 + 0.3 * np.sin(2 * np.pi * month / 12) + (0.4 if month in [11, 12] else 0)

                # Trend factor (slight growth)
                days_from_start = (date - start_date).days
                trend = 1.0 + (days_from_start / n_days) * 0.2

                # Category multiplier
                cat_multipliers = {
                    'Electronics': 1.5, 'Clothing': 1.0, 'Home & Garden': 0.8,
                    'Sports': 0.9, 'Books': 0.6
                }

                # Region multiplier
                region_multipliers = {
                    'North America': 1.4, 'Europe': 1.2, 'Asia Pacific': 1.0, 'Latin America': 0.7
                }

                # Base values with noise
                base_revenue = 1000 * seasonality * trend * cat_multipliers[category] * region_multipliers[region]
                revenue = max(0, np.random.normal(base_revenue, base_revenue * 0.2))

                units = int(revenue / np.random.uniform(50, 200))
                profit_margin = np.random.uniform(0.15, 0.35)
                profit = revenue * profit_margin

                data.append({
                    'date': date,
                    'category': category,
                    'region': region,
                    'revenue': round(revenue, 2),
                    'units': units,
                    'profit': round(profit, 2),
                    'profit_margin': round(profit_margin * 100, 2)
                })

    return pd.DataFrame(data)

@st.cache_data
def generate_user_data(n_users: int = 500, seed: int = 42) -> pd.DataFrame:
    """
    Generate synthetic user/customer data

    Args:
        n_users: Number of user records to generate
        seed: Random seed for reproducibility

    Returns:
        DataFrame with user demographics and behavior data
    """
    np.random.seed(seed)

    countries = ['USA', 'UK', 'Germany', 'France', 'Japan', 'Canada']
    genders = ['Male', 'Female', 'Other']

    data = []
    for i in range(n_users):
        age = np.random.randint(18, 75)

        # Spend correlates with age and session duration
        session_duration = np.random.exponential(15) + 5  # minutes
        base_spend = 50 + (age * 0.5) + (session_duration * 2)
        spend = max(0, np.random.normal(base_spend, 20))

        # Satisfaction 1-5
        satisfaction = np.random.choice([1, 2, 3, 4, 5], p=[0.05, 0.1, 0.2, 0.35, 0.3])

        # Churn probability based on satisfaction
        churn_prob = {1: 0.4, 2: 0.25, 3: 0.15, 4: 0.08, 5: 0.03}[satisfaction]
        churned = np.random.random() < churn_prob

        data.append({
            'user_id': f'USER_{i+1:04d}',
            'age': age,
            'gender': np.random.choice(genders, p=[0.48, 0.48, 0.04]),
            'country': np.random.choice(countries),
            'session_duration': round(session_duration, 2),
            'spend': round(spend, 2),
            'satisfaction': satisfaction,
            'churned': churned,
            'signup_date': datetime.now() - timedelta(days=np.random.randint(1, 365))
        })

    return pd.DataFrame(data)

def get_country_revenue_mapping(df_sales: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate sales data by country for geographic visualization
    Maps regions to representative countries for choropleth display
    """
    region_to_country = {
        'North America': 'USA',
        'Europe': 'DEU',
        'Asia Pacific': 'JPN',
        'Latin America': 'BRA'
    }

    country_data = df_sales.groupby('region').agg({
        'revenue': 'sum',
        'profit': 'sum',
        'units': 'sum'
    }).reset_index()

    country_data['iso_alpha'] = country_data['region'].map(region_to_country)
    country_data['country'] = country_data['region'].map({
        'North America': 'United States',
        'Europe': 'Germany',
        'Asia Pacific': 'Japan',
        'Latin America': 'Brazil'
    })

    return country_data