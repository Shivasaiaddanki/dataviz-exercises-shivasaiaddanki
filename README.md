# Data Visualization Exercises — Weeks 1–10

**Repository:** [dataviz-exercises-shivasaiaddanki](https://github.com/Shivasaiaddanki/dataviz-exercises-shivasaiaddanki)

## About This Repository

This repository contains my weekly Data Visualization coursework, exercises, practical implementations, quizzes, and interactive dashboards.

The work focuses on learning Python-based data visualization, exploring datasets, understanding visual design principles, and building interactive dashboards using Plotly and Streamlit.

## Technologies Used

- Python 3.11
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Plotly Express
- Streamlit
- Git and GitHub

## Weekly Coursework

### Week 01 — Introduction to Plotly

**Notebook:** `lecture01_plotly_introduction.ipynb`

Topics:
- Introduction to Plotly
- Interactive data visualization
- Creating charts using Python
- Exploring and visualizing stock-price data

### Week 02 — Bar Charts and Design Principles

Files:
- `lecture02_notes.ipynb`
- `lecture02_exercise.ipynb`
- `lecture02_model_answer.ipynb`

Dataset: World Happiness dataset

Topics:
- Vertical bar charts
- Horizontal bar charts
- Stacked bar charts
- Top 8 and Bottom 8 comparisons
- Regional GDP and Freedom comparisons
- Data visualization design principles

### Week 03 — Data Visualization Exercises

Files:
- `lecture03_notes.ipynb`
- `lecture03_exercise.ipynb`
- `lecture03_model_answer.ipynb`

This week contains lecture notes, practical visualization exercises, and model answers.

### Week 04 — Data Visualization Exercises

Files:
- `lecture04_notes.ipynb`
- `lecture04_exercise.ipynb`
- `lecture04_model_answer.ipynb`

This week contains additional practical exercises and model solutions for developing data visualization skills.

### Week 05 — Distribution Charts: Airbnb London

**Notebook:** `lecture05_exercise.ipynb`

**Dataset:** `airbnb_london.csv`

Topics:
- Histogram visualization
- Horizontal box plots
- Distribution analysis
- Comparing Airbnb activity across London boroughs
- Interpreting median values and distributions

### Week 06 — Geographic Visualization

**Notebook:** `lecture06_exercise.ipynb`

Topics:

**Task 1 — World Choropleth**
- Gapminder dataset for 2007
- Country-level life expectancy
- Deviation from the global average
- Diverging colour scale centred at zero

**Task 2 — Africa Choropleth**
- GDP per capita visualization
- African countries
- GeoJSON geographic data

### Week 07 — Hierarchical Visualization

**Notebook:** `lecture07_exercise.ipynb`

**Dataset:** `global_energy_mix.csv`

Topics:

**Task 1 — Fossil Fuel Treemap**
- Regional and country-level hierarchy
- Coal, oil, and natural gas
- Fossil fuel dependency

**Task 2 — Low-Carbon Energy**
- Treemap visualization
- Horizontal bar chart
- Country-level low-carbon energy comparisons

**Task 3 — 100% Stacked Bar Chart**
- Coal, oil, and natural gas comparison
- Regional fossil energy distribution
- Coal dependency analysis

### Week 08 — Data Visualization Quiz

**Notebook:** `dataviz_quiz.ipynb`

**Dataset:** `world_population.csv`

Topics:
- Practical data visualization questions
- Population data exploration
- Creating and interpreting charts
- Applying visualization concepts

### Week 09 — Interactive World Happiness Dashboard

**Application:** `minimal_app_4.py`

**Dataset:** `world_happiness_2023.csv`

Built an interactive dashboard using Streamlit and Plotly.

Features:
- Region selection
- Top-N country filtering
- KPI metrics
- Happiness ranking bar chart
- GDP per capita versus happiness scatter plot
- Deviation from global average
- Interactive chart annotations

**Screenshots:** `week09/screenshots/`

### Week 10 — CO2 Emissions Explorer Dashboard

**Application:** `lecture10_app.py`

**Dataset:** `co2_emissions.csv`

Built an interactive dashboard to explore CO2 emissions across countries and regions.

Features:
- Region filter
- Country multi-selection
- Year range selection (2000–2022)
- Total CO2 emissions metric
- CO2 emissions per capita option
- Time-series line chart
- Country ranking bar chart

**Screenshots:** `week10/screenshots/`

## Repository Structure

```text
dataviz-exercises-shivasaiaddanki/
│
├── week01/
│
├── week02/
│   └── data/
│
├── week03/
│
├── week04/
│
├── week05/
│
├── week06/
│
├── week07/
│
├── week08/
│
├── week08-quiz/
│
├── week09/
│   ├── screenshots/
│   ├── minimal_app.py
│   ├── minimal_app_1.py
│   ├── minimal_app_2.py
│   ├── minimal_app_3.py
│   ├── minimal_app_4.py
│   └── requirements.txt
│
├── week10/
│   ├── screenshots/
│   │   └── dashboard.png
│   ├── lecture10_app.py
│   ├── lecture10_notes.ipynb
│   └── requirements.txt
│
└── README.md
```

*Note: Each weekly folder contains its corresponding notebooks, datasets, or application files.*

## How to Run the Projects

### 1. Clone the repository

```bash
git clone https://github.com/Shivasaiaddanki/dataviz-exercises-shivasaiaddanki.git
```

### 2. Open the project

```bash
cd dataviz-exercises-shivasaiaddanki
```

### 3. Install dependencies

For Week 10:

```bash
pip install -r week10/requirements.txt
```

### 4. Run the Week 10 dashboard

```bash
python -m streamlit run week10/lecture10_app.py
```

For Week 9:

```bash
python -m streamlit run week09/minimal_app_4.py
```

Open the local URL provided by Streamlit in your browser.

## Learning Outcomes

Through these weekly exercises, I have developed practical experience in:

- Working with structured datasets using Pandas.
- Creating interactive visualizations using Plotly.
- Understanding different chart types and their applications.
- Applying colour scales and visualization design principles.
- Exploring geographic data using choropleth maps.
- Building hierarchical visualizations using treemaps.
- Analysing distributions using histograms and box plots.
- Developing interactive dashboards using Streamlit.
- Using Git and GitHub for version control and project management.
