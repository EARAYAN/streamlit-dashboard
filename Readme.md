# 📊 Business Analytics Dashboard

A modern, interactive analytics dashboard built with **Streamlit**, **Plotly**, and **Pandas** — showcasing executive KPIs, sales performance, user behavior, geographic insights, and revenue forecasting.

![Dashboard Screenshot](https://via.placeholder.com/1200x600.png?text=Dashboard+Screenshot+Here)  
*(Replace this placeholder with a real screenshot once deployed)*

## ✨ Features

- **Executive Overview** — real-time KPIs, revenue trend, category breakdown, weekday/month heatmap, churn gauge
- **Sales Analysis** — stacked monthly revenue, revenue vs profit bubbles, region × category comparison
- **User Insights** — age & gender distribution, spend by country, satisfaction scores, session vs spend trend
- **Geographic Distribution** — world choropleth + proportional bubble map
- **Revenue Forecasting** — 12-week outlook per category with confidence bands
- Global sidebar filters: date range, product categories, regions
- Responsive Plotly charts with consistent branding
- Custom CSS styling for professional look & feel
- Modular architecture (`utils/` package) for maintainability
- Cached data generation & filtering for fast performance

## 🛠️ Tech Stack

| Layer            | Technology                          | Purpose                              |
|------------------|-------------------------------------|--------------------------------------|
| Framework        | Streamlit ≥ 1.32                    | Interactive web app                  |
| Visualization    | Plotly Express & Graph Objects      | Interactive charts & maps            |
| Data Processing  | Pandas ≥ 2.0, NumPy                 | Data wrangling & aggregation         |
| Caching          | `@st.cache_data`                    | Performance optimization             |
| Styling          | Custom CSS injection                | Branded appearance                   |
| Synthetic Data   | NumPy random distributions          | Realistic demo dataset               |

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/ASAPUI/streamlit-visualization-dashboard.git
cd streamlit-visualization-dashboard
## License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
## License

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.