import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Iris.csv")

# Display dataset information
print("\nDataset Information:")
df.info()

# Display statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Visualization 1: Species count
df['Species'].value_counts().plot(kind='bar')
plt.title('Species Distribution')
plt.xlabel('Species')
plt.ylabel('Count')
plt.show()

# Visualization 2: Sepal Length Distribution
df['SepalLengthCm'].plot(kind='hist')
plt.title('Sepal Length Distribution')
plt.xlabel('Sepal Length (cm)')
plt.show()