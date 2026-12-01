import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
import streamlit as st


# Define the path to the CSV file
stock_name = input("Please select a symbol; MSFT, AAPL, or AMZN: ")
if stock_name == "MSFT":
    csv_file_path = r'C:\Users\alexl\Downloads\msftcsvdata.csv'
elif stock_name == "AAPL":
    csv_file_path = r'C:\Users\alexl\Downloads\aaplcsvdata.csv'
elif stock_name == "AMZN":
    csv_file_path = r'C:\Users\alexl\Downloads\amzncsvdata.csv'
else:
    print("This symbol is not available")
    exit()

# Read the CSV file into a Pandas DataFrame
df = pd.read_csv(csv_file_path)

# df -> parquet
parquet_file = f'{stock_name}df.parquet.gzip'
df.to_parquet(parquet_file, compression='gzip') 

df_parquet = pd.read_parquet(parquet_file)

print(df_parquet.head())


with st.container():
    st.set_page_config(page_title="My Webpage", page_icon=":tada:")
    st.subheader("Subheader")
    st.title("Graph")
with st.container():
    st.write("---")
    st.header("Graph")