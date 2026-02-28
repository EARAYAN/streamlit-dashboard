# DOCUMENTATION.md

## Business Analytics Dashboard – Architecture & Implementation Details

**Version:** 1.0  
**Last updated:** February 2026  
**Purpose of this document:** Provide developers, maintainers, and contributors with a clear understanding of the system's structure, design decisions, data flow, and extension points.

### 1. High-Level Architecture

**Core principles:**
- Single-file entry point (`app.py`) for simplicity and fast iteration
- Modular utilities in `utils/` package → separation of concerns
- Global filters applied **once** → passed downstream (avoids duplication)
- Heavy use of `@st.cache_data` → excellent performance even on reloads
- All visualizations built with **Plotly** (consistent API + interactivity)
- Synthetic data generation → easy demo + easy replacement with real sources

### 2. File Responsibilities

| File / Folder                  | Responsibility                                                                 | Key Functions / Classes                     |
|-------------------------------|--------------------------------------------------------------------------------|---------------------------------------------|
| `app.py`                      | Entry point, page config, sidebar, routing, global filtering                   | Main orchestration, routing via `if/elif`   |
| `requirements.txt`            | Python dependencies                                                            | —                                           |
| `utils/__init__.py`           | Package exports – makes `from utils import ...` clean                          | Re-exports popular functions                |
| `utils/data_generation.py`    | Synthetic data creation + country mapping for geo viz                          | `generate_sales_data()`, `generate_user_data()` |
| `utils/styling.py`            | Custom CSS injection, color palettes, Plotly config                            | `inject_custom_css()`, `get_color_palette()` |
| `utils/charts.py`             | All Plotly figure factories (reusable, consistent styling)                     | `create_revenue_trend()`, `create_choropleth()`, etc. |
| `utils/forecasting.py`        | Mock forecasting logic + confidence intervals                                  | `generate_forecast()`                       |
| `.streamlit/config.toml`      | (optional, still in test ) Theme colors, server settings                                       | —                                           |
| `.streamlit/secrets.toml`     | (optional, gitignored,still in test) Database/API credentials if real data is added          | —                                           |

### 3. Data Flow

1. **Raw data generation**  
   `generate_sales_data()` → daily sales records  
   `generate_user_data()` → user behavior records  
   Both decorated with `@st.cache_data` → computed once per session (or TTL)

2. **Global filtering** (in `app.py`)  
   Sidebar widgets → `date_range`, `categories`, `regions`  
   → `get_filtered_data()` wrapper → creates `df_sales`, `df_users` (filtered copies)

3. **Page rendering**  
   Each page receives already-filtered DataFrames  
   → calls KPI functions / chart factories → `st.plotly_chart(..., use_container_width=True)`

4. **Forecasting**  
   `generate_forecast()` aggregates to weekly → applies rolling mean + trend + noise  
   → confidence bands widen over time  
   → rendered via `create_forecast_chart()`

### 4. Caching Strategy

| Cached Item                   | Decorator         | TTL / Keying                                 | Purpose                              |
|-------------------------------|-------------------|----------------------------------------------|--------------------------------------|
| Sales data generation         | `@st.cache_data`  | Default (session lifetime)                   | Avoid recomputing synthetic data     |
| User data generation          | `@st.cache_data`  | Default                                      | Same                                 |
| Filtered DataFrames           | `@st.cache_data`  | Implicit via inputs (date_range, lists)      | Fast filter changes                  |
| Forecast computation          | `@st.cache_data`  | Default                                      | Expensive weekly aggregation         |

→ **Refresh button** → `st.cache_data.clear()` → forces regeneration

### 5. Styling & Theming

- **Custom CSS** injected via `inject_custom_css()`  
  - Gradient backgrounds, hover effects on metrics  
  - Branded sidebar, buttons, charts containers  
- **Color palette** centralized in `get_color_palette()`  
- **Plotly consistency** via `template='plotly_white'`, custom colors, transparent backgrounds

### 6. Extension Points

**Adding real data sources**  
Replace `generate_sales_data()` with:

```python
@st.cache_data(ttl="30m")
def load_sales_data():
    return pd.read_csv("data/sales.csv", parse_dates=["date"])
    # or pd.read_sql(...), pd.read_parquet(...), etc.