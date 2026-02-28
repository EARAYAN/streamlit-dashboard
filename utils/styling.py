"""
Styling Utilities
Custom CSS injection and theme management
"""
import streamlit as st

def inject_custom_css():
    """
    Inject custom CSS for branded dashboard appearance
    Includes metric cards, charts, and layout enhancements
    """
    custom_css = """
    <style>
        /* Main app background */
        .stApp {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }

        /* Metric cards */
        div[data-testid="stMetric"] {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 10px 25px rgba(102, 126, 234, 0.3);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }

        div[data-testid="stMetric"]:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 35px rgba(102, 126, 234, 0.4);
        }

        div[data-testid="stMetric"] label {
            color: white !important;
            font-weight: 600;
            font-size: 0.9rem;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        div[data-testid="stMetric"] div {
            color: white !important;
            font-size: 2rem;
            font-weight: 700;
        }

        /* Sidebar styling */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #2E4057 0%, #1a2634 100%);
            border-right: 3px solid #667eea;
        }

        section[data-testid="stSidebar"] .stSelectbox label,
        section[data-testid="stSidebar"] .stSlider label,
        section[data-testid="stSidebar"] .stMultiSelect label {
            color: #F0F4FF !important;
            font-weight: 600;
        }

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3 {
            color: #667eea !important;
        }

        /* Headers */
        h1 {
            color: #2E4057;
            font-weight: 800;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
            margin-bottom: 30px;
        }

        h2 {
            color: #764ba2;
            font-weight: 700;
            margin-top: 30px;
        }

        h3 {
            color: #667eea;
            font-weight: 600;
        }

        /* Dataframes */
        .stDataFrame {
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }

        /* Charts container */
        .js-plotly-plot {
            border-radius: 15px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
            background: white;
            padding: 15px;
        }

        /* Buttons */
        .stButton > button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 25px;
            padding: 12px 30px;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        }

        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
        }

        /* Info boxes */
        .stInfo {
            background: linear-gradient(135deg, #667eea20 0%, #764ba220 100%);
            border-left: 4px solid #667eea;
            border-radius: 10px;
        }

        /* Expander */
        .streamlit-expanderHeader {
            background: linear-gradient(135deg, #667eea10 0%, #764ba210 100%);
            border-radius: 10px;
            font-weight: 600;
        }

        /* Custom KPI container */
        .kpi-container {
            display: flex;
            justify-content: space-between;
            gap: 20px;
            margin-bottom: 30px;
        }

        /* Loading spinner */
        .stSpinner > div {
            border-top-color: #667eea !important;
        }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)

def get_chart_config():
    """
    Returns default Plotly configuration for consistent styling
    """
    return {
        'displayModeBar': True,
        'displaylogo': False,
        'modeBarButtonsToRemove': ['lasso2d', 'select2d'],
        'toImageButtonOptions': {
            'format': 'png',
            'filename': 'chart_export',
            'height': 800,
            'width': 1200,
            'scale': 2
        }
    }

def get_color_palette():
    """
    Returns branded color palette for charts
    """
    return {
        'primary': ['#667eea', '#764ba2', '#f093fb', '#f5576c', '#4facfe'],
        'sequential': ['#667eea', '#7c85e6', '#928ce2', '#a893de', '#be9ada'],
        'diverging': ['#f5576c', '#f093fb', '#667eea', '#4facfe', '#43e97b'],
        'background': '#FFFFFF',
        'text': '#2E4057',
        'grid': '#E0E0E0'
    }