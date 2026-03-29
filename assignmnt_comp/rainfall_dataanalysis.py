import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the dataset
# Replace 'rainfall_data.csv' with the actual name of your Kaggle file
df = pd.read_csv('rainfall_data.csv')

# 2. Data Preparation: Combine Year and Month into a 'Date' column
df['Date'] = pd.to_datetime(df[['Year', 'Month']].assign(day=1))

# Set a nice visual style for all plots
sns.set_theme(style="whitegrid")

# ---------------------------------------------------------
# CHART 1: Line Chart — Rainfall Over Time
# ---------------------------------------------------------
plt.figure(figsize=(12, 5))
sns.lineplot(data=df, x='Date', y='Precipitation', color='teal', linewidth=1.5)
plt.title('Chart 1: Total Rainfall (Precipitation) Over Time', fontsize=14)
plt.xlabel('Year')
plt.ylabel('Precipitation (mm)')
plt.show()

# ---------------------------------------------------------
# CHART 2: Line Chart — Temperature vs Rainfall (Dual Y-Axis)
# ---------------------------------------------------------
fig, ax1 = plt.subplots(figsize=(12, 6))

# Plot Temperature on primary Y-axis
ax1.set_xlabel('Date')
ax1.set_ylabel('Temperature (°C)', color='tab:red', fontsize=12)
sns.lineplot(data=df, x='Date', y='Temperature', color='tab:red', ax=ax1, label='Temp')
ax1.tick_params(axis='y', labelcolor='tab:red')

# Create a second Y-axis for Rainfall
ax2 = ax1.twinx()
ax2.set_ylabel('Precipitation (mm)', color='tab:blue', fontsize=12)
sns.lineplot(data=df, x='Date', y='Precipitation', color='tab:blue', alpha=0.4, ax=ax2, label='Rain')
ax2.tick_params(axis='y', labelcolor='tab:blue')

plt.title('Chart 2: Temperature vs Rainfall Trends', fontsize=14)
fig.tight_layout()
plt.show()

# ---------------------------------------------------------
# CHART 3: Bar Chart — Average Monthly Rainfall
# ---------------------------------------------------------
# Group by Month and calculate the mean
monthly_avg = df.groupby('Month')['Precipitation'].mean().reset_index()

plt.figure(figsize=(10, 5))
sns.barplot(data=monthly_avg, x='Month', y='Precipitation', palette='Blues_d')
plt.title('Chart 3: Average Monthly Rainfall (Seasonality)', fontsize=14)
plt.xlabel('Month (1=Jan, 12=Dec)')
plt.ylabel('Average Precipitation (mm)')
plt.show()

# ---------------------------------------------------------
# CHART 4: Scatter Plot — Rainfall vs Temperature
# ---------------------------------------------------------
plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x='Precipitation', y='Temperature', hue='Temperature', palette='coolwarm', alpha=0.7)
plt.title('Chart 4: Correlation between Rainfall and Temperature', fontsize=14)
plt.xlabel('Precipitation (mm)')
plt.ylabel('Temperature (°C)')
plt.legend(title='Temp Range')
plt.show()
