# 🏙️ Smart City IoT Sensor Data Analysis

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-Data_Manipulation-150458.svg)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Data_Visualization-yellow.svg)
![Seaborn](https://img.shields.io/badge/Seaborn-Statistical_Plotting-lightgreen.svg)
![SciPy](https://img.shields.io/badge/SciPy-Scientific_Computing-blue.svg)

## 📌 Project Overview
This project presents an end-to-end data science lifecycle focused on **Smart City Environmental Sensor Data Analysis**. Analyzing time-series data captured from simulated physical city sensors (temperature, humidity, air quality index), this pipeline cross-references complex climate mapping with the practical delivery and logistical efficiency of ongoing municipal smart-city projects.

This project was built to satisfy comprehensive academic rubrics encompassing data extraction, preprocessing, statistical inference modeling, and elementary machine learning.

## 📊 Core Features & Implementation
- **Data Preprocessing Pipeline (`Pandas`)**: Reconstructed unstructured inputs, standardized broken chaotic `datetime64` records, and securely imputed localized `NaN` variables utilizing aggregated arithmetic boundaries.
- **Exploratory Data Analysis (EDA)**: Engineered complex rolling averages and dynamic completion bounds to isolate missing telemetry data and locate abnormal sensor outliers logically using standard absolute Z-Scores and Covariance metrics.
- **Advanced Visualizations (`Matplotlib` & `Seaborn`)**: Generated robust customized density clusters, variance scatter metrics, bar structures, probability heatmaps, and covariance visualizations mapped directly onto continuous time series variables.
- **Statistical Operations (`SciPy`)**: Extracted baseline distributions natively utilizing rigorous hypothesis testing models:
  - **T-Test**: Independent probabilistic verification mapping cross-city temperature divergence. 
  - **Shapiro-Wilk Test**: Executed normality validation directly exposing non-gaussian outlier distributions statistically mapping true P-values.
- **Machine Learning Integrations**: Leveraged continuous standard baseline Linear Regression mathematics algorithmically generating dynamic `slope` and `intercept` coordinates modeling logistically assigned projects towards estimated completed capacities seamlessly overlaying the projection onto analytical scatter configurations. 

## 📂 Repository Structure
*   `smart_home_analysis.py`: The executable raw Python script containing the entire modeling infrastructure stripped of typical runtime comments per strict grading constraints.
*   `smart_city_sensor_data.csv`: The core synthetic mock dataset designed utilizing rigorous randomized variance and temporal abnormalities. 
*   `smart_home_report.md`: The formalized complete scientific breakdown and academic conclusion reporting out all core derivations formally.

## 🚀 How to Run
Ensure your Python environment is set up with standard data science tooling. 
1. **Clone the repository:**
```bash
git clone https://github.com/AHSAN-888/Smart_home.git
cd Smart_home
```
2. **Execute the analysis module:**
```bash
python3 smart_home_analysis.py
```
> *Note: Close out popup plots sequentially to proceed with algorithmic evaluations printed consecutively to the terminal.*

## 📈 Visual Highlights
*(The script will output 5 professional diagrams dynamically)*
- **Bar Chart**: City funding vs Infrastructure
- **Time-Series Graph**: Timeline progressions natively overlaid with an independent moving average pipeline.
- **Seaborn Density KDE**: Plotting fundamental probabilistic Gaussian curves.
- **Box Plot Arrays**: Temperature quartile distributions separated by City identifiers.
- **Linear Trend/Regression Line**: Intersect mapping predictions dynamically layered via Unsupervised ML parameters.

---
*Created as part of the INT375: Data Science Toolbox curriculum.*
