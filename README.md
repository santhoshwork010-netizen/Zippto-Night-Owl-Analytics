# Zippto Night Owl Analytics

An interactive Streamlit dashboard and notebook-based analysis of Zippto food-delivery orders. The project explores night-time demand, customer behaviour, delivery operations, unit economics, and a free-delivery experiment.

## Dashboard

The dashboard provides five views:

- **Executive** - headline order, revenue, customer, and delivery metrics.
- **Customers** - sales and customer behaviour.
- **Profitability** - day/night unit economics and a break-even scenario simulator.
- **Operations** - delivery performance and operational trends.
- **Experiment** - results and statistical analysis for the free-delivery A/B test.

Most views can be filtered by city, week, delivery time band, experiment group, and day/night period.

## Run locally (Windows)

From the project root, create and activate a virtual environment, install the dashboard dependencies, and launch Streamlit:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade -r Dashboard\requirements.txt
python -m streamlit run Dashboard\app.py
```

Streamlit prints a local URL in the terminal, usually `http://localhost:8501`.

## Data requirements

The dashboard expects these local files:

- `Data\cleaned\orders_with_economics.csv` - required for the Executive, Customers, Profitability, and Operations views.
- `Data\raw\experiment_assignment.csv` and the experiment result CSVs in `outputs\experiment\` - required for the Experiment view.

The raw and cleaned data directories are excluded by `.gitignore`, so they may not be present in a fresh checkout. Keep the source files in `Data\raw\` and create the cleaned data and analysis outputs using the notebooks in `Notebook\`. The app displays an error with the missing file path if a required dataset is unavailable.

## Project layout

| Path | Purpose |
| --- | --- |
| `Dashboard\` | Streamlit application, views, charts, styles, and dashboard tests |
| `Data\raw\` | Source order, customer, store, rider, cost, and experiment-assignment data |
| `Data\cleaned\` | Cleaned orders and order-level economics used by the dashboard |
| `Notebook\` | Numbered notebooks for data understanding, cleaning, analysis, experiments, and forecasting |
| `outputs\` | Generated KPI, experiment, customer-behaviour, forecasting, and chart outputs |
| `static\` | Hero artwork served as a dashboard background image |
| `.streamlit\config.toml` | Dashboard theme configuration |

## Run tests

With the project dependencies installed, run the dashboard tests from the project root:

```powershell
python -m unittest discover -s Dashboard -p "test_*.py"


## 🚀 Live Interactive Dashboard

[Click here to explore the Zippto Night Owl Analytics Dashboard](https://zippto-night-owl-analytics-ksqnqqnuvus89z79bnj6t4.streamlit.app/)

Explore five interactive dashboard sections:

- Executive Overview
- Sales & Customer Behaviour
- Unit Economics & Profitability
- Delivery & Operational Performance
- A/B Testing & Experiment Analysis

---
```

