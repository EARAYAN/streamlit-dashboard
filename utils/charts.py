"""
Chart Generation Utilities
Helper functions for creating consistent Plotly visualizations
"""
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from utils.styling import get_color_palette

def create_kpi_gauge(value: float, title: str, min_val: float = 0, 
                     max_val: float = 100, threshold: float = 50) -> go.Figure:
    """
    Create a gauge chart for KPI display
    """
    colors = get_color_palette()

    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=value,
        title={'text': title, 'font': {'size': 24, 'color': colors['text']}},
        delta={'reference': threshold, 'relative': True},
        gauge={
            'axis': {'range': [min_val, max_val], 'tickwidth': 1},
            'bar': {'color': colors['primary'][0]},
            'bgcolor': 'white',
            'borderwidth': 2,
            'bordercolor': colors['text'],
            'steps': [
                {'range': [min_val, max_val * 0.33], 'color': '#ff6b6b'},
                {'range': [max_val * 0.33, max_val * 0.66], 'color': '#feca57'},
                {'range': [max_val * 0.66, max_val], 'color': '#48dbfb'}
            ],
            'threshold': {
                'line': {'color': 'red', 'width': 4},
                'thickness': 0.75,
                'value': threshold
            }
        }
    ))

    fig.update_layout(
        height=300,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font={'color': colors['text']}
    )

    return fig

def create_revenue_trend(df: pd.DataFrame, x_col: str = 'date', 
                         y_col: str = 'revenue') -> go.Figure:
    """
    Create an area chart for revenue trends
    """
    colors = get_color_palette()

    fig = px.area(
        df, 
        x=x_col, 
        y=y_col,
        color_discrete_sequence=colors['primary'],
        template='plotly_white'
    )

    fig.update_traces(
        fill='tozeroy',
        line=dict(width=3),
        hovertemplate='Date: %{x}<br>Revenue: $%{y:,.2f}<extra></extra>'
    )

    fig.update_layout(
        title='Revenue Trend Over Time',
        xaxis_title='Date',
        yaxis_title='Revenue ($)',
        hovermode='x unified',
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )

    return fig

def create_category_pie(df: pd.DataFrame, values_col: str = 'revenue',
                        names_col: str = 'category') -> go.Figure:
    """
    Create a donut chart for category breakdown
    """
    colors = get_color_palette()

    agg_df = df.groupby(names_col)[values_col].sum().reset_index()

    fig = px.pie(
        agg_df,
        values=values_col,
        names=names_col,
        hole=0.4,
        color_discrete_sequence=colors['primary'],
        template='plotly_white'
    )

    fig.update_traces(
        textposition='outside',
        textinfo='percent+label',
        hovertemplate='%{label}<br>$%{value:,.2f}<br>(%{percent})<extra></extra>'
    )

    fig.update_layout(
        title='Revenue by Category',
        showlegend=True,
        legend=dict(orientation='h', yanchor='bottom', y=-0.2),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )

    return fig

def create_heatmap(df: pd.DataFrame, date_col: str = 'date', 
                   value_col: str = 'revenue') -> go.Figure:
    """
    Create a heatmap of revenue by month and day of week
    """
    df_copy = df.copy()
    df_copy['month'] = df_copy[date_col].dt.month_name()
    df_copy['day_of_week'] = df_copy[date_col].dt.day_name()

    pivot = df_copy.pivot_table(
        values=value_col,
        index='month',
        columns='day_of_week',
        aggfunc='mean'
    )

    # Reorder
    month_order = ['January', 'February', 'March', 'April', 'May', 'June',
                   'July', 'August', 'September', 'October', 'November', 'December']
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

    pivot = pivot.reindex([m for m in month_order if m in pivot.index])
    pivot = pivot.reindex([d for d in day_order if d in pivot.columns], axis=1)

    fig = px.imshow(
        pivot,
        labels=dict(x='Day of Week', y='Month', color='Avg Revenue'),
        color_continuous_scale='Viridis',
        aspect='auto'
    )

    fig.update_layout(
        title='Revenue Heatmap: Month vs Day of Week',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )

    return fig

def create_stacked_bar(df: pd.DataFrame, x_col: str, y_col: str, 
                       color_col: str) -> go.Figure:
    """
    Create stacked bar chart
    """
    colors = get_color_palette()

    fig = px.bar(
        df,
        x=x_col,
        y=y_col,
        color=color_col,
        color_discrete_sequence=colors['primary'],
        template='plotly_white',
        barmode='stack'
    )

    fig.update_layout(
        title=f'{y_col.title()} by {x_col.title()}',
        xaxis_title=x_col.title(),
        yaxis_title=y_col.title(),
        legend_title=color_col.title(),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )

    return fig

def create_bubble_scatter(df: pd.DataFrame, x_col: str = 'revenue',
                          y_col: str = 'profit', size_col: str = 'units',
                          color_col: str = 'category') -> go.Figure:
    """
    Create bubble scatter plot
    """
    colors = get_color_palette()

    fig = px.scatter(
        df,
        x=x_col,
        y=y_col,
        size=size_col,
        color=color_col,
        color_discrete_sequence=colors['primary'],
        template='plotly_white',
        size_max=50,
        hover_data=[size_col]
    )

    fig.update_traces(
        marker=dict(opacity=0.7, line=dict(width=2, color='DarkSlateGrey'))
    )

    fig.update_layout(
        title=f'{y_col.title()} vs {x_col.title()}',
        xaxis_title=x_col.title(),
        yaxis_title=y_col.title(),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )

    return fig

def create_choropleth(df: pd.DataFrame, locations_col: str = 'iso_alpha',
                      values_col: str = 'revenue') -> go.Figure:
    """
    Create world choropleth map
    """
    fig = px.choropleth(
        df,
        locations=locations_col,
        color=values_col,
        hover_name='country',
        color_continuous_scale='Viridis',
        scope='world',
        template='plotly_white'
    )

    fig.update_layout(
        title='Revenue by Region',
        geo=dict(showframe=False, showcoastlines=True),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )

    return fig

def create_bubble_map(df: pd.DataFrame) -> go.Figure:
    """
    Create bubble map on world geography
    """
    country_coords = {
        'USA': {'lat': 37.0902, 'lon': -95.7129},
        'DEU': {'lat': 51.1657, 'lon': 10.4515},
        'JPN': {'lat': 36.2048, 'lon': 138.2529},
        'BRA': {'lat': -14.2350, 'lon': -51.9253}
    }

    df['lat'] = df['iso_alpha'].map(lambda x: country_coords.get(x, {}).get('lat', 0))
    df['lon'] = df['iso_alpha'].map(lambda x: country_coords.get(x, {}).get('lon', 0))

    fig = px.scatter_geo(
        df,
        lat='lat',
        lon='lon',
        size='revenue',
        color='revenue',
        hover_name='country',
        color_continuous_scale='Viridis',
        size_max=50,
        template='plotly_white'
    )

    fig.update_layout(
        title='Revenue Distribution (Bubble Map)',
        geo=dict(showframe=False, showcoastlines=True),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )

    return fig

def create_forecast_chart(df: pd.DataFrame) -> go.Figure:
    """
    Create forecast chart with confidence intervals
    """
    colors = get_color_palette()
    fig = go.Figure()

    for category in df['category'].unique():
        cat_data = df[df['category'] == category].sort_values('week_start')

        historical = cat_data[cat_data['type'] == 'historical']
        forecast = cat_data[cat_data['type'] == 'forecast']

        color = colors['primary'][list(df['category'].unique()).index(category) % len(colors['primary'])]

        # Historical line
        if not historical.empty:
            fig.add_trace(go.Scatter(
                x=historical['week_start'],
                y=historical['revenue'],
                mode='lines',
                name=f'{category} (Historical)',
                line=dict(color=color, width=3),
                legendgroup=category
            ))

        # Forecast line
        if not forecast.empty:
            fig.add_trace(go.Scatter(
                x=forecast['week_start'],
                y=forecast['revenue'],
                mode='lines',
                name=f'{category} (Forecast)',
                line=dict(color=color, width=3, dash='dash'),
                legendgroup=category
            ))

            # Confidence interval
            fig.add_trace(go.Scatter(
                x=forecast['week_start'].tolist() + forecast['week_start'].tolist()[::-1],
                y=forecast['upper_bound'].tolist() + forecast['lower_bound'].tolist()[::-1],
                fill='toself',
                fillcolor=f'rgba{tuple(list(int(color.lstrip("#")[i:i+2], 16) for i in (0, 2, 4)) + [0.2])}',
                line=dict(color='rgba(255,255,255,0)'),
                name=f'{category} (Confidence)',
                showlegend=False,
                legendgroup=category
            ))

    fig.update_layout(
        title='Revenue Forecast with Confidence Intervals',
        xaxis_title='Week',
        yaxis_title='Revenue ($)',
        hovermode='x unified',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        legend=dict(orientation='h', yanchor='bottom', y=-0.3)
    )

    return fig