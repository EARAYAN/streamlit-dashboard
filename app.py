# app.py
"""
Main Streamlit Application - Business Analytics Dashboard
Orchestrates layout, filters, data loading and page routing.
"""

import streamlit as st
import pandas as pd
from datetime import date, timedelta

# ── Import from your utils package ───────────────────────────────────────
from utils import (
    # data
    generate_sales_data,
    generate_user_data,
    get_country_revenue_mapping,
    # styling
    inject_custom_css,
    get_chart_config,
    # charts
    create_revenue_trend,
    create_category_pie,
    create_heatmap,
    create_stacked_bar,
    create_bubble_scatter,
    create_choropleth,
    create_bubble_map,
    create_forecast_chart,
    create_kpi_gauge,
    # forecasting
    generate_forecast,
)

# ── Page config & branding ───────────────────────────────────────────────
st.set_page_config(
    page_title="Business Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply your custom styling
inject_custom_css()

# ── Sidebar ──────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("📊 Analytics Dashboard")

    # Navigation
    page = st.selectbox(
        "Select View",
        [
            "🎯 Executive Overview",
            "📈 Sales Analysis",
            "👥 User Insights",
            "🌍 Geographic Distribution",
            "🔮 Revenue Forecasting",
        ],
        key="page_nav"
    )

    st.divider()
    st.subheader("Global Filters")

    # Date range selector – sensible default: last 12 months
    today = date.today()
    default_start = today - timedelta(days=365)
    date_range = st.date_input(
        "Date Range",
        value=(default_start, today),
        min_value=date(2022, 1, 1),
        max_value=today
    )

    # Categories & Regions (using the ones from your data generation)
    categories = st.multiselect(
        "Categories",
        options=['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books'],
        default=[]
    )

    regions = st.multiselect(
        "Regions",
        options=['North America', 'Europe', 'Asia Pacific', 'Latin America'],
        default=[]
    )

    if st.button("Refresh Data & Cache", type="primary"):
        st.cache_data.clear()
        st.success("Cache cleared. Data will reload.", icon="🔄")
        st.rerun()

# ── Load raw data (cached) ───────────────────────────────────────────────
with st.spinner("Loading datasets..."):
    df_sales_raw = generate_sales_data(n_days=730)      # ~2 years
    df_users_raw  = generate_user_data(n_users=1200)

# ── Apply global filters once ────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def get_filtered_data(_df_sales, _df_users, date_range, categories, regions):
    df_s = _df_sales.copy()
    df_u = _df_users.copy()

    # Date filter (sales only)
    if len(date_range) == 2 and date_range[0] is not None and date_range[1] is not None:
        start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
        df_s = df_s[(df_s['date'] >= start) & (df_s['date'] <= end)]

    # Category filter
    if categories:
        df_s = df_s[df_s['category'].isin(categories)]

    # Region filter
    if regions:
        df_s = df_s[df_s['region'].isin(regions)]
        # optional: filter users if you later add region to users

    return df_s, df_u

df_sales, df_users = get_filtered_data(
    df_sales_raw, df_users_raw, date_range, categories, regions
)

# ── Page Routing ─────────────────────────────────────────────────────────
if page == "🎯 Executive Overview":

    st.header("Executive Overview")

    # KPIs
    cols = st.columns(4)
    total_rev   = df_sales['revenue'].sum()
    total_units = df_sales['units'].sum()
    total_profit = df_sales['profit'].sum()
    margin_pct  = (total_profit / total_rev * 100) if total_rev > 0 else 0
    churn_pct   = df_users['churned'].mean() * 100 if not df_users.empty else 0

    with cols[0]:
        st.metric("Total Revenue", f"${total_rev:,.0f}")
    with cols[1]:
        st.metric("Units Sold", f"{total_units:,}")
    with cols[2]:
        st.metric("Net Profit", f"${total_profit:,.0f}")
    with cols[3]:
        st.metric("Profit Margin", f"{margin_pct:.1f}%")

    st.markdown("---")

    # Main charts
    col_left, col_right = st.columns([3, 2])

    with col_left:
        trend_fig = create_revenue_trend(df_sales)
        st.plotly_chart(trend_fig, use_container_width=True, config=get_chart_config())

        pie_fig = create_category_pie(df_sales)
        st.plotly_chart(pie_fig, use_container_width=True, config=get_chart_config())

    with col_right:
        heat_fig = create_heatmap(df_sales)
        st.plotly_chart(heat_fig, use_container_width=True, config=get_chart_config())

        gauge_fig = create_kpi_gauge(churn_pct, "Customer Churn Rate", max_val=40, threshold=15)
        st.plotly_chart(gauge_fig, use_container_width=True, config=get_chart_config())

elif page == "📈 Sales Analysis":

    st.header("Sales Deep Dive")

    monthly = df_sales.groupby([df_sales['date'].dt.to_period('M'), 'category'])['revenue'].sum().reset_index()
    monthly['date'] = monthly['date'].dt.to_timestamp()

    st.subheader("Monthly Revenue by Category")
    stacked_fig = create_stacked_bar(monthly, 'date', 'revenue', 'category')
    st.plotly_chart(stacked_fig, use_container_width=True, config=get_chart_config())

    st.subheader("Revenue vs Profit")
    bubble_fig = create_bubble_scatter(df_sales.sample(8000) if len(df_sales)>8000 else df_sales)
    st.plotly_chart(bubble_fig, use_container_width=True, config=get_chart_config())

    st.subheader("Performance by Region & Category")
    grouped = df_sales.groupby(['region', 'category'])['revenue'].sum().reset_index()
    grouped_fig = create_stacked_bar(grouped, 'region', 'revenue', 'category')
    st.plotly_chart(grouped_fig, use_container_width=True, config=get_chart_config())

elif page == "👥 User Insights":

    st.header("User & Customer Insights")

    col1, col2 = st.columns(2)

    with col1:
        # Age distribution would require better hist function – placeholder
        st.info("Age & gender distribution chart placeholder")
        # You can extend charts.py with px.histogram if needed

    with col2:
        st.subheader("Current Churn Risk")
        churn_pct = df_users['churned'].mean() * 100 if not df_users.empty else 0
        gauge = create_kpi_gauge(churn_pct, "Churn Rate", max_val=40, threshold=12)
        st.plotly_chart(gauge, use_container_width=True)

    st.caption("More user charts can be added by extending charts.py (histogram, boxplot, scatter + trendline…)")

elif page == "🌍 Geographic Distribution":

    st.header("Geographic Revenue Distribution")

    country_df = get_country_revenue_mapping(df_sales)

    col1, col2 = st.columns(2)

    with col1:
        choropleth_fig = create_choropleth(country_df)
        st.plotly_chart(choropleth_fig, use_container_width=True, config=get_chart_config())

    with col2:
        bubble_fig = create_bubble_map(country_df)
        st.plotly_chart(bubble_fig, use_container_width=True, config=get_chart_config())

elif page == "🔮 Revenue Forecasting":

    st.header("Revenue Forecasting (12 weeks)")

    with st.spinner("Generating forecast..."):
        forecast_df = generate_forecast(df_sales, weeks_ahead=12)

    forecast_fig = create_forecast_chart(forecast_df)
    st.plotly_chart(forecast_fig, use_container_width=True, config=get_chart_config())

    st.subheader("Forecast Table (next 12 weeks)")
    st.dataframe(
        forecast_df[forecast_df['type']=='forecast']
        [['week_start','category','revenue','lower_bound','upper_bound']]
        .round(0)
        .sort_values(['category','week_start'])
    )

# ── Footer ───────────────────────────────────────────────────────────────
st.markdown("---")
st.caption("Dashboard built with Streamlit • Data refreshed " + 
           st.cache_data.get_cache_info(generate_sales_data)['last_run'].strftime("%Y-%m-%d %H:%M") 
           if 'last_run' in st.cache_data.get_cache_info(generate_sales_data) else "—")