#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jun  5 09:48:06 2026

@author: dina.deifallah
"""


import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration, title and data source
st.set_page_config(page_title="World Happiness Report", page_icon="🌐", layout='wide')
st.title("🌍 World Happiness Dashboard")
st.caption("Source: World Happiness Report 2023 | Kaggle")

# Data Ingestion
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / 'week02' / 'data' / 'world_happiness_2023.csv'

df = pd.read_csv(DATA_PATH)
df.columns = ['Country','Region','Score','GDP','Social_Support',
              'Life_Expectancy','Freedom','Generosity','Corruption']

# Side bar filters
with st.sidebar:
    st.header("Filters")
    regions = ['All Regions'] + sorted(df['Region'].unique().tolist())
    selected_region = st.selectbox("Region", regions)
    top_n = st.slider("Show top N", 5, 25, 15)
    

# filter data by region and top_n
filtered = df if selected_region == 'All Regions' else df[df['Region'] == selected_region]
top = filtered.nlargest(top_n, 'Score').sort_values('Score')



# KPI row 
col1, col2, col3 = st.columns(3)
col1.metric("Countries", len(filtered))
col2.metric("Avg Score", f"{filtered['Score'].mean():.2f}",
            f"{filtered['Score'].mean()-df['Score'].mean():+.2f} vs global")
col3.metric("Happiest", filtered.nlargest(1,'Score')['Country'].values[0])

st.divider()

# create top bar chart
fig = px.bar(top, x='Score', y='Country', orientation='h',
             labels={'Score': 'Happiness Score (0–10)', 'Country': ''},
             template='plotly_white', 
             title=f'Happiest {len(filtered)} Countries in 2023 - {selected_region}',
             height=600)

fig.update_layout(title_font=dict(family='Arial', size=13, color='slategrey'),
                  xaxis=dict(range=[0, 8.0]))


st.plotly_chart(fig, width='stretch') 

st.divider()
st.caption("Built with Streamlit + Plotly")


# ==========================================
# CLASS EXERCISE: Diverging Colour Scale
# ==========================================

st.divider()

st.header("GDP vs Happiness — Global Comparison")

# Calculate global average happiness
global_avg = df['Score'].mean()

# Create a separate dataframe for the scatter plot
scatter_data = filtered.copy()

# Calculate deviation from global average
scatter_data['Score_Deviation'] = (
    scatter_data['Score'] - global_avg
)

# Calculate symmetric colour range around zero
max_deviation = abs(scatter_data['Score_Deviation']).max()

# Create scatter plot
fig2 = px.scatter(
    scatter_data,
    x='GDP',
    y='Score',
    color='Score_Deviation',
    hover_name='Country',
    color_continuous_scale='RdBu_r',
    color_continuous_midpoint=0,
    range_color=[-max_deviation, max_deviation],
    title='GDP per Capita vs Happiness Score',
    labels={
        'GDP': 'GDP per Capita',
        'Score': 'Happiness Score',
        'Score_Deviation': 'Deviation from Global Average'
    },
    template='plotly_white'
)

# Add global average reference line
fig2.add_hline(
    y=global_avg,
    line_dash='dash',
    line_color='black'
)

# Label the meaningful midpoint
fig2.add_annotation(
    x=0.98,
    y=global_avg,
    xref='paper',
    yref='y',
    text='Midpoint: Global Average (0 deviation)',
    showarrow=False,
    xanchor='right',
    yshift=15
)

# Customize chart
fig2.update_layout(height=600)

# Display chart
st.plotly_chart(fig2, width='stretch')
