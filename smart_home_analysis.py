import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings

warnings.filterwarnings('ignore')

df = pd.read_csv('smart_city_sensor_data.csv')

df.rename(columns=lambda x: str(x).strip(), inplace=True)
df['city'] = df['city'].astype(str).str.strip()

df.dropna(how='all', inplace=True)

df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
df.dropna(subset=['timestamp'], inplace=True)

numeric_columns = ['temperature', 'humidity', 'aqi', 'projects', 'total_amount', 'completed_projects']
for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors='coerce')
    df[col] = df[col].fillna(df[col].mean())

df['completion_rate'] = df['completed_projects'] / df['projects']

df = df.sort_values('timestamp').reset_index(drop=True)
df['temp_rolling_avg'] = df['temperature'].rolling(window=3, min_periods=1).mean()

print(df.describe())
print(df[numeric_columns].cov())

z_scores = np.abs(stats.zscore(df['temperature']))
outliers = df[z_scores > 2.5]
print(outliers[['timestamp', 'city', 'temperature']])

city_a = df[df['city'] == 'Amaravati']['temperature']
city_b = df[df['city'] == 'Tirupati']['temperature']
t_stat, t_pval = stats.ttest_ind(city_a, city_b, nan_policy='omit')
print(t_stat, t_pval)

stat, p_value = stats.shapiro(df['temperature'])
print(stat, p_value)

slope, intercept, r_value, p_reg_value, std_err = stats.linregress(df['projects'], df['completed_projects'])
print(slope, intercept)

plt.figure(figsize=(10, 6))
df.groupby('city')['total_amount'].mean().plot(kind='bar', color='teal', edgecolor='black')
plt.title('Average Total Amount by City')
plt.xlabel('City')
plt.ylabel('Average Amount')
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 6))
plt.scatter(df['projects'], df['completed_projects'], color='darkorange', alpha=0.7, edgecolors='black', s=80)
regression_line = intercept + slope * df['projects']
plt.plot(df['projects'], regression_line, color='red', linestyle='--', label='Linear Regression')
plt.title('Linear Regression Model: Projects vs Completed')
plt.xlabel('Projects Assigned')
plt.ylabel('Projects Completed')
plt.legend()
plt.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 6))
sns.boxplot(x='city', y='temperature', data=df, palette='Set2')
plt.title('Temperature Boxplot by City')
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 8))
sns.heatmap(df[numeric_columns].cov(), annot=True, cmap='YlGnBu', fmt='.2f', linewidths=0.5)
plt.title('Covariance Matrix Heatmap')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 6))
sns.histplot(df['temperature'], kde=True, color='mediumblue', bins=10)
plt.title('Probability Distribution of Temperature')
plt.xlabel('Temperature')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 8))
sns.heatmap(df[numeric_columns + ['completion_rate']].corr(), annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.show()
