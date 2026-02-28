"""
Real Data Connectors
Fetch live data from external APIs and databases
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import streamlit as st

# Try to import yfinance, handle if not installed
try:
    import yfinance as yf
    YFINANCE_AVAILABLE = True
except ImportError:
    YFINANCE_AVAILABLE = False
    print("Warning: yfinance not installed. Install with: pip install yfinance")

@st.cache_data(ttl=3600)
def fetch_stock_data(tickers: list = None, period: str = "1y", interval: str = "1d") -> pd.DataFrame:
    """
    Fetch real stock market data from Yahoo Finance

    Args:
        tickers: List of stock symbols (e.g., ['AAPL', 'MSFT', 'GOOGL'])
        period: Data period (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max)
        interval: Data interval (1m, 2m, 5m, 15m, 30m, 60m, 90m, 1h, 1d, 5d, 1wk, 1mo, 3mo)

    Returns:
        DataFrame with stock data formatted like sales_data
    """
    if not YFINANCE_AVAILABLE:
        raise ImportError("yfinance is required. Install with: pip install yfinance")

    if tickers is None:
        # Default tech stocks as "product categories"
        tickers = {
            'AAPL': 'Electronics',
            'MSFT': 'Software',
            'AMZN': 'Retail',
            'GOOGL': 'Advertising',
            'TSLA': 'Automotive',
            'NVDA': 'Semiconductors'
        }

    all_data = []

    for ticker, category in tickers.items():
        try:
            # Download stock data
            stock = yf.Ticker(ticker)
            hist = stock.history(period=period, interval=interval)

            if hist.empty:
                continue

            # Reset index to make date a column
            hist = hist.reset_index()

            # Format to match our dashboard structure
            for _, row in hist.iterrows():
                # Use Volume as "units sold"
                # Use Close price as "revenue per unit"
                # Calculate metrics
                volume = int(row['Volume']) if not pd.isna(row['Volume']) else 0
                close_price = row['Close'] if not pd.isna(row['Close']) else 0

                # Simulate revenue (price * volume / 100 to make it realistic)
                revenue = (close_price * volume) / 100

                # Simulate profit margin (varies by category)
                margin_map = {
                    'Electronics': 0.25,
                    'Software': 0.70,
                    'Retail': 0.15,
                    'Advertising': 0.60,
                    'Automotive': 0.18,
                    'Semiconductors': 0.45
                }
                profit_margin = margin_map.get(category, 0.20)
                profit = revenue * profit_margin

                all_data.append({
                    'date': row['Date'] if isinstance(row['Date'], datetime) else pd.to_datetime(row['Date']),
                    'category': category,
                    'region': np.random.choice(['North America', 'Europe', 'Asia Pacific', 'Latin America']),
                    'revenue': round(revenue, 2),
                    'units': max(1, int(volume / 1000)),  # Scale down volume
                    'profit': round(profit, 2),
                    'profit_margin': round(profit_margin * 100, 2),
                    'ticker': ticker,
                    'close_price': round(close_price, 2),
                    'high': round(row['High'], 2) if not pd.isna(row['High']) else close_price,
                    'low': round(row['Low'], 2) if not pd.isna(row['Low']) else close_price,
                    'open': round(row['Open'], 2) if not pd.isna(row['Open']) else close_price
                })

        except Exception as e:
            st.warning(f"Error fetching {ticker}: {str(e)}")
            continue

    if not all_data:
        raise ValueError("No data fetched. Check your internet connection or ticker symbols.")

    return pd.DataFrame(all_data)

@st.cache_data(ttl=1800)
def fetch_crypto_data(symbols: list = None, days: int = 365) -> pd.DataFrame:
    """
    Fetch cryptocurrency data using yfinance

    Args:
        symbols: List of crypto symbols (e.g., ['BTC-USD', 'ETH-USD'])
        days: Number of days of history

    Returns:
        DataFrame with crypto data
    """
    if not YFINANCE_AVAILABLE:
        raise ImportError("yfinance is required.")

    if symbols is None:
        symbols = {
            'BTC-USD': 'Digital Assets',
            'ETH-USD': 'Smart Contracts',
            'SOL-USD': 'DeFi',
            'ADA-USD': 'Blockchain'
        }

    all_data = []
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)

    for symbol, category in symbols.items():
        try:
            crypto = yf.Ticker(symbol)
            hist = crypto.history(start=start_date, end=end_date)

            if hist.empty:
                continue

            hist = hist.reset_index()

            for _, row in hist.iterrows():
                volume = int(row['Volume']) if not pd.isna(row['Volume']) else 0
                close_price = row['Close'] if not pd.isna(row['Close']) else 0

                # Crypto has higher volatility, different metrics
                market_cap_proxy = close_price * volume
                revenue = market_cap_proxy / 10000  # Scale appropriately

                all_data.append({
                    'date': pd.to_datetime(row['Date']),
                    'category': category,
                    'region': 'Global',
                    'revenue': round(revenue, 2),
                    'units': max(1, int(volume / 100)),
                    'profit': round(revenue * 0.15, 2),  # Crypto trading fees
                    'profit_margin': 15.0,
                    'symbol': symbol,
                    'close_price': round(close_price, 2),
                    'high': round(row['High'], 2),
                    'low': round(row['Low'], 2)
                })

        except Exception as e:
            st.warning(f"Error fetching {symbol}: {str(e)}")
            continue

    return pd.DataFrame(all_data)

@st.cache_data(ttl=3600)
def fetch_forex_data(pairs: list = None, period: str = "1y") -> pd.DataFrame:
    """
    Fetch foreign exchange data

    Args:
        pairs: List of currency pairs (e.g., ['EURUSD=X', 'GBPUSD=X'])
        period: Data period

    Returns:
        DataFrame with forex data
    """
    if not YFINANCE_AVAILABLE:
        raise ImportError("yfinance is required.")

    if pairs is None:
        pairs = {
            'EURUSD=X': 'Europe',
            'GBPUSD=X': 'UK',
            'JPYUSD=X': 'Japan',
            'CNYUSD=X': 'China'
        }

    all_data = []

    for pair, region in pairs.items():
        try:
            forex = yf.Ticker(pair)
            hist = forex.history(period=period)

            if hist.empty:
                continue

            hist = hist.reset_index()

            for _, row in hist.iterrows():
                close_price = row['Close']
                # Simulate trading volume based on price movement
                volume = int(np.random.uniform(100000, 1000000))

                all_data.append({
                    'date': pd.to_datetime(row['Date']),
                    'category': 'Currency Trading',
                    'region': region,
                    'revenue': round(close_price * volume / 1000, 2),
                    'units': volume,
                    'profit': round(close_price * volume / 1000 * 0.02, 2),
                    'profit_margin': 2.0,
                    'pair': pair,
                    'exchange_rate': round(close_price, 4)
                })

        except Exception as e:
            st.warning(f"Error fetching {pair}: {str(e)}")
            continue

    return pd.DataFrame(all_data)

def get_real_time_summary(tickers: list = None) -> dict:
    """
    Get real-time summary statistics for dashboard KPIs

    Returns:
        Dictionary with current market summary
    """
    if not YFINANCE_AVAILABLE:
        return {}

    if tickers is None:
        tickers = ['AAPL', 'MSFT', 'AMZN', 'GOOGL', 'TSLA', 'NVDA']

    summary = {
        'total_market_cap': 0,
        'avg_change_percent': 0,
        'gainers': 0,
        'losers': 0,
        'last_updated': datetime.now()
    }

    changes = []

    for ticker in tickers:
        try:
            stock = yf.Ticker(ticker)
            info = stock.info
            hist = stock.history(period="2d")

            if len(hist) >= 2:
                prev_close = hist['Close'].iloc[-2]
                curr_close = hist['Close'].iloc[-1]
                change_pct = ((curr_close - prev_close) / prev_close) * 100
                changes.append(change_pct)

                if change_pct > 0:
                    summary['gainers'] += 1
                else:
                    summary['losers'] += 1

                summary['total_market_cap'] += info.get('marketCap', 0)
        except:
            continue

    if changes:
        summary['avg_change_percent'] = np.mean(changes)

    return summary

def convert_to_dashboard_format(df: pd.DataFrame, data_type: str = "stock") -> pd.DataFrame:
    """
    Convert various data formats to standard dashboard format

    Args:
        df: Input DataFrame
        data_type: Type of data (stock, crypto, forex)

    Returns:
        Standardized DataFrame
    """
    # Ensure required columns exist
    required_cols = ['date', 'category', 'region', 'revenue', 'units', 'profit', 'profit_margin']

    for col in required_cols:
        if col not in df.columns:
            if col == 'date':
                df[col] = datetime.now()
            elif col == 'region':
                df[col] = 'Global'
            elif col in ['revenue', 'profit']:
                df[col] = 0.0
            elif col == 'units':
                df[col] = 0
            elif col == 'profit_margin':
                df[col] = 20.0

    return df[required_cols + [c for c in df.columns if c not in required_cols]]