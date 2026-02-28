"""
Utils Package for Streamlit Dashboard

This package contains utility modules for data generation, styling,
chart creation, and forecasting functionality.

Modules:
    data_generation: Synthetic data creation for sales and users
    styling: CSS injection and visual theme management
    charts: Plotly chart wrapper functions
    forecasting: Time series prediction utilities

Example:
    >>> from utils import generate_sales_data, inject_custom_css
    >>> df = generate_sales_data(n_days=365)
    >>> inject_custom_css()
"""

__version__ = "1.0.0"
__author__ = "Dashboard Team"

# Import commonly used functions for convenient access
from .data_generation import (
    generate_sales_data,
    generate_user_data,
    get_country_revenue_mapping
)

from .styling import (
    inject_custom_css,
    get_chart_config,
    get_color_palette
)

from .charts import (
    create_revenue_trend,
    create_category_pie,
    create_heatmap,
    create_stacked_bar,
    create_bubble_scatter,
    create_choropleth,
    create_bubble_map,
    create_forecast_chart,
    create_kpi_gauge
)

from .forecasting import (
    generate_forecast,
    calculate_forecast_accuracy
)

# Define what gets imported with "from utils import *"
__all__ = [
    # Data Generation
    "generate_sales_data",
    "generate_user_data",
    "get_country_revenue_mapping",
    # Styling
    "inject_custom_css",
    "get_chart_config",
    "get_color_palette",
    # Charts
    "create_revenue_trend",
    "create_category_pie",
    "create_heatmap",
    "create_stacked_bar",
    "create_bubble_scatter",
    "create_choropleth",
    "create_bubble_map",
    "create_forecast_chart",
    "create_kpi_gauge",
    # Forecasting
    "generate_forecast",
    "calculate_forecast_accuracy"
]