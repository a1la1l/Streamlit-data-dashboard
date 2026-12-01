# Streamlit-data-dashboard
Interactive Python &amp; Streamlit web app for uploading CSV datasets, filtering data, and generating customizable charts.
- Upload any `.csv` file directly in the browser
- Toggle the data preview and chart view on or off
- Filter data by column and value
- Pick X/Y axes, resize charts with sliders, and switch between area, bar, line, and scatter plots
- Automatically parses `Date` columns and cleans `$` and `,` from financial columns (`Open`, `High`, `Low`, `Close`, `Volume`)
built with
- Python, Streamlit, Pandas, Matplotlib, Plotly

- `streamlit3.py` - Main app. Upload CSVs, toggle the data preview and graph, pick chart types (area, bar, line, scatter), and resize with sliders. Automatically cleans `$` signs and dates.
- `streamlit1.py` - Earlier version kept here because it has the column/value data filter.
- `python4.py` - Script for converting stock CSVs into compressed `.parquet.gzip` files.
