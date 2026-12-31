# Retail Sales Analytics Dashboard

An interactive retail analytics dashboard built for the Exploratory Data Analysis project. It uses Python, Pandas, NumPy, Matplotlib, Seaborn and Streamlit.

## Dataset setup (required before first run)

This project is designed for Tableau's **Sample - Superstore** dataset. The commonly distributed Orders table has **9,994 rows and 21 columns**, satisfying the assignment's minimum of 1,000 rows and 10 columns. The dataset contains fictional training transactions, not real company sales.

1. Run `python download_dataset.py` from the project folder (requires internet), or open the [public CSV copy on GitHub](https://github.com/DataScienceRoadMapDSRM/Tableau-Dashboards-info/blob/main/Sample%20-%20Superstore.csv) and download the raw file.
2. Ensure the file is named `Sample - Superstore.csv` and placed inside the `data/` folder. Keep the original filename.

The upstream repository is a public GitHub repository. The source page does not clearly state a separate dataset license. Before submission, confirm with your instructor whether this public sample is acceptable and cite the source URL above in your submission. Tableau describes Sample Superstore as a sample training dataset in its [official help documentation](https://help.tableau.com/current/pro/desktop/en-us/find_good_datasets.htm). Do not describe it as real commercial data.

## Install and run (Windows)

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Open Terminal and run:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Streamlit will show a local URL (usually `http://localhost:8501`). Open it in your browser.

## Features

- KPI cards: total sales, total profit, unique orders, units sold and profit margin.
- Six sidebar controls: order-date range, category dropdown, numerical sales slider, region multi-select, keyword search and reset button.
- All ten required chart types update from the same filtered DataFrame: pie, histogram, line, bar, scatter, box, heatmap, area, count and violin.
- Data preparation: duplicate removal, date parsing, numeric conversion and removal of rows missing core analysis fields. Original downloaded CSV is not overwritten.

## Project structure

```text
retail_dashboard_project/
├── data/
│   └── Sample - Superstore.csv   # download separately; see Dataset setup
├── notebooks/
│   └── analysis.ipynb            # exploratory analysis
├── download_dataset.py          # downloads the CSV into data/
├── app.py                        # Streamlit app
├── charts.py                     # ten visualization functions
├── filters.py                    # linked filtering logic
├── requirements.txt
└── README.md
```

## Suggested analysis questions

- Which category and sub-category contribute the most sales?
- How do sales change month by month?
- Which categories have the strongest and weakest profit performance?
- Is there a relationship between sales and profit?
- How are numerical measures correlated?

## Important academic note

This is a starter implementation. Review the analysis, verify the dataset source/license with your instructor, run the app on your own computer, and be prepared to explain the cleaning steps, each chart, and how the filters work. Your instructor's project brief asks students to confirm the dataset before building.
