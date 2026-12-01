import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import datetime
import numpy as np
import plotly.express as px

#testsourc
#st.write('Hello World')
#st.write({"key": ["value"]})
st.title("Data Dashboard")
uploaded_file = st.file_uploader("Upload a CSV file", type="csv")

if uploaded_file is not None: #if the file is not null/inexistant
    #csv->df
    df = pd.read_csv(uploaded_file)
                                                                                                          


    toggle_table=st.toggle('Show Data Preview')
    if toggle_table:
        st.subheader("Data Preview")#subheader
        st.write(df.head())#displays first 5 rows of df and the headers

    toggle_graph=st.toggle('Show Graph')
    if toggle_graph:
        columns = df.columns.tolist() #get a list of all column names

        st.subheader("Plot")
        x_column=st.selectbox("Select x axis column",columns)
        y_column=st.selectbox("Select y axis column",columns)
        
        #select box so user can select type of graph
        plot_type=["Area","Bar","Line","Scatter"]
        st.subheader("Plot Type")
        selected_plot_type=st.selectbox("Select a plot type",plot_type)

        #slider for chart size
        chart_width = st.slider('Chart Width', min_value=1, max_value=25, value=10)
        chart_height = st.slider('Chart Height', min_value=1, max_value=25, value=8)

        #button
        if st.button("Generate Plot"):
            #turn x and y columns(lists) into dataframes
            x_data=df[x_column]
            y_data=df[y_column]

            #turn dataframes into date time objects
            date_target_columns = ['Date']
            if x_column in date_target_columns:
                x_data = pd.to_datetime(df[x_column])
            elif y_column in date_target_columns:
                y_data = pd.to_datetime(df[y_column]) 

            #turn money quantities into floats after replacing $ sign with nothing
            float_target_columns = ['Close', 'Volume', 'Open', 'High', 'Low']
            if x_column in float_target_columns:
                df[x_column] = df[x_column].replace('[\$,]', '', regex=True).astype(float)
                x_data = df[x_column].astype(float)
            elif y_column in float_target_columns:
                df[y_column] = df[y_column].replace('[\$,]', '', regex=True).astype(float)
                y_data = df[y_column].astype(float)
        
            #chart type
            fig, ax = plt.subplots(figsize=(chart_width, chart_height))
            if selected_plot_type == "Area":
                ax.fill_between(x_data, y_data, step='mid', alpha=0.4)
                ax.set_title("Area Chart")
            elif selected_plot_type == "Bar":
                ax.bar(x_data, y_data)
                ax.set_title("Bar Chart")
            elif selected_plot_type == "Line":
                ax.plot(x_data, y_data)
                ax.set_title("Line Chart")
                
            elif selected_plot_type == "Scatter":
                toggle_trendline=st.toggle('Show Trendline')
                if toggle_trendline:
                    ax.scatter(x_data, y_data,trendline="ols")
                else:
                    ax.scatter(x_data, y_data)
                ax.set_title("Scatter Plot")

            #setting axis labels
            ax.set_xlabel(x_column)
            ax.set_ylabel(y_column)

            #scaling axis labels
            if pd.api.types.is_numeric_dtype(x_data):
                ax.set_xticks([x_data.min(), (x_data.max()+x_data.min())/2, x_data.max()])
            if pd.api.types.is_numeric_dtype(y_data):
                ax.set_yticks([y_data.min(), (y_data.max()+y_data.min())/2, y_data.max()])
            
            if pd.api.types.is_datetime64_any_dtype(x_data):
                ax.tick_params(axis='x', labelrotation=45)

            st.pyplot(fig)
        else:
            st.write("Waiting on file upload...")

#random dots on a map
from numpy.random import default_rng as rng

df = pd.DataFrame(
    {
        "col1": rng(0).standard_normal(1000) / 50 + 37.76,
        "col2": rng(1).standard_normal(1000) / 50 + -122.4,
        "col3": rng(2).standard_normal(1000) * 100,
        "col4": rng(3).standard_normal((1000, 4)).tolist(),
    }
)

st.map(df, latitude="col1", longitude="col2", size="col3", color="col4")

#population map
import pydeck as pdk
df = pd.DataFrame(
    rng(0).standard_normal((1000, 2)) / [50, 50] + [37.76, -122.4],
    columns=["lat", "lon"],
)

st.pydeck_chart(
    pdk.Deck(
        map_style=None,  # Use Streamlit theme to pick map style
        initial_view_state=pdk.ViewState(
            latitude=37.76,
            longitude=-122.4,
            zoom=11,
            pitch=50,
        ),
        layers=[
            pdk.Layer(
                "HexagonLayer",
                data=df,
                get_position="[lon, lat]",
                radius=200,
                elevation_scale=4,
                elevation_range=[0, 1000],
                pickable=True,
                extruded=True,
            ),
            pdk.Layer(
                "ScatterplotLayer",
                data=df,
                get_position="[lon, lat]",
                get_color="[200, 30, 0, 160]",
                get_radius=200,
            ),
        ],
    )
)

