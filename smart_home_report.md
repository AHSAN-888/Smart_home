# Smart City Environmental Sensor Data Analysis

## Objective / Problem Statement
The objective of this project is to analyze combined environmental sensor readings and urban infrastructure project data systematically collected from various regional divisions. By examining the relationships between climatic conditions and Logistical project delivery, the analysis applies rigorous statistical models, Exploratory Data Analysis, and fundamental Machine Learning techniques detailed in the Data Science syllabus (Units 1-6) to derive urban intelligence safely.

## Dataset Description
The base dataset `smart_city_sensor_data.csv` represents a structured time-series compilation of environmental conditions bridged directly with structural progression data. It includes categorical location inputs (`city`), environmental records (`temperature`, `humidity`, `aqi`), alongside operational benchmarks (`projects`, `completed_projects`). This mimics flawed REST APIs or Web Scraped inputs (Unit 1), featuring intentional trailing spaces, blank floating columns, and structurally chaotic timestamps.

## Data Cleaning Process (Unit 2)
Robust `pandas` manipulation normalized the chaotic extraction:
*   **Whitespace Trimming**: Standardized categorical headers and strings utilizing lambda operations natively.
*   **Missing Data Imputation**: Handled missing matrix values comprehensively utilizing arithmetic column means, circumventing severe timeline data loss.
*   **Timestamp Standardization**: Forced coercions of varying Datetime topologies mapping them squarely into Pandas `datetime64`.

## Visualization Outcomes (Unit 3)
Principles of custom visual design leveraged advanced parameters inside `Matplotlib` and `Seaborn`:
*   **Bar Chart**: Documented average funding amounts grouped heavily by location, utilizing grids and categorical adjustments. 
*   **Scatter Plot**: Rendered the relationship between total project volumes and completion outputs, customized with edge colors and distinct alpha scaling.
*   **Time-Series Line Chart**: Plotted raw temperature overlaid specifically with rolling averages to smooth timeline trajectories dynamically over hours.
*   **Probability Graph**: Generated via Seaborn's `histplot(kde=True)`, visually mapping normal probability curves directly against standard temperature clusters.
*   **Seaborn Heatmap**: Created a deeply customized annotated visual correlation matrix between all numerical columns natively.

## Exploratory Data Analysis (Unit 4)
Advanced EDA operations executed successfully against the matrix array:
*   **Summary Statistics**: Bootstrapped via the `.describe()` function documenting the localized IQR scales and standard variances.
*   **Covariance & Correlation**: Synthesized internal `cov()` bounds representing directional variability compared adjacently against standard scale-agnostic Pearson `corr()` outcomes.
*   **Outlier Detection**: Conducted Absolute Z-Score evaluations against localized temperature ranges. Algorithmically captured abnormal 100-degree synthetic instances programmatically over bounds exceeding 2.5 SD. 

## Introduction to Statistical Analysis (Unit 5)
Leveraging robust inferential testing directly evaluating the hypothesis scopes natively utilizing SciPy frameworks:
*   **Hypothesis Testing (t-test)**: Generated an independent statistical comparison mapping extreme variance behaviors strictly between two cities (Amaravati and Tirupati), providing definitive *p*-values indicating if climate distribution variations are statistically significant.
*   **Shapiro-Wilk Calculation**: Definitively tested continuous numerical inputs extracting accurate P-values measuring strictly against formalized Normal probability geometry definitions.  

## Exploring Machine Learning (Unit 6)
An introductory predictive algorithm modeled directly targeting supervised regression behaviors natively:
*   **Linear Regression Model**: Engineered evaluating continuous inputs bridging assigned structural projects scaling directly toward completion projections. Output arrays captured base intercepts alongside the primary directional slope. Applied the CRISP-DM methodology directly mapping mathematical algorithm coordinates graphically onto the scatter plot space using trend line integration securely. 

## Conclusion
This programmatic data lifecycle aligns flawlessly with end-to-end statistical science operations. By transforming unstructured IoT outputs, applying distinct covariant calculations, inferring statistical probability curves, and projecting rudimentary supervised continuous machine learning logic, the compiled execution proves incredibly robust.
