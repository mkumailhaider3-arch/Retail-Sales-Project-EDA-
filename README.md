# Retail Sales Analytics Dashboard

Interactive EDA dashboard built with Python, Pandas, Plotly and Streamlit.

## Dataset setup
The dashboard expects `data/Sample - Superstore.csv`. If the file is not present, `download_dataset.py` automatically downloads the public Sample Superstore CSV when the app starts.

Dataset source: [DataScienceRoadMapDSRM / Tableau-Dashboards-info](https://github.com/DataScienceRoadMapDSRM/Tableau-Dashboards-info)

The dataset is a commonly used fictional Sample Superstore dataset, not real company transaction data. Please retain the source attribution.

## Run locally (Windows)
1. Install Python 3.10 or newer.
2. Extract the ZIP file.
3. Open the extracted folder in VS Code.
4. Open Terminal and run:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud
1. Upload all project files and folders to the root of your GitHub repository.
2. Ensure `app.py`, `requirements.txt`, `download_dataset.py`, `charts.py`, and `filters.py` are at repository root.
3. Ensure the `data/` folder exists (it may be empty; the app downloads the dataset automatically).
4. On Streamlit Community Cloud, select the repository, branch `main`, and main file path `app.py`.
5. Deploy.

## Features
- KPI summary: sales, profit, orders and customers
- Region, category, segment and date filters
- Monthly sales trend
- Category and regional performance
- Profit by sub-category
- Customer segment contribution
- Filtered data preview and CSV export
