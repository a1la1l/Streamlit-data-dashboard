import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

#test
#st.write('Hello World')
#st.write({"key": ["value"]})

st.title("Data Dashboard")
uploaded_file = st.file_uploader("Upload a CSV file", type="csv")

if uploaded_file is not None: #if the file is not null/inexistant
    #st.write("File uploaded...")
    df=pd.read_csv(uploaded_file)#csv->df

    st.subheader("Data Preview")#subheader
    st.write(df.head())#displays first 5 rows of df and the headers

    #st.subheader("Data Summary")
    #st.write(df.describe())#give the num of not-empty values, mean, standard dev, min, 25% 50% and 75$ percentile, max

    st.subheader("Filter Data")
    columns = df.columns.tolist() #get a list of all column names
    selected_column = st.selectbox("Select column to filter by", columns)#create a selectbox with the columns as the selection
    unique_values = df[selected_column].unique()#get a dataframe containing the unique values from the selected column
    selected_value = st.selectbox("Select value", unique_values)#create a dropdown to select from the unique values df
    filtered_df = df[df[selected_column]==selected_value]
    st.write(filtered_df)

    st.subheader("Plot")
    x_column=st.selectbox("Select x axis column",columns)
    y_column=st.selectbox("Select y axis column",columns)

    if st.button("Generate Plot"):
        st.line_chart(filtered_df.set_index(x_column)[y_column])
    else:
        st.write("Waiting on file upload...")
