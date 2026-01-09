# ============================================
# COMPLETE DATA ANALYSIS PROJECT - SINGLE FILE
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -------------------------------
# 1. FILE PATHS
# -------------------------------
DATA_PATH = "data/dataset.csv"
CLEANED_DATA_PATH = "data/cleaned_data.csv"
FINAL_DATA_PATH = "data/final_analyzed_data.csv"
IMAGE_FOLDER = "images"

# Create images folder if not exists
os.makedirs(IMAGE_FOLDER, exist_ok=True)

# -------------------------------
# 2. DATA ACQUISITION
# -------------------------------
print("Loading dataset...")
df = pd.read_csv(DATA_PATH)

print("\nFirst 5 rows of data:")
print(df.head())

print("\nDataset Info:")
print(df.info())

# -------------------------------
# 3. DATA CLEANING
# -------------------------------
print("\nCleaning data...")

# Remove duplicates
df.drop_duplicates(inplace=True)

# Handle missing values
df.fillna(method="ffill", inplace=True)

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Save cleaned data
df.to_csv(CLEANED_DATA_PATH, index=False)

print("Data cleaning completed.")

# -------------------------------
# 4. DATA ANALYSIS
# -------------------------------
print("\nPerforming analysis...")

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Group-wise analysis
category_avg = df.groupby("category")["value"].mean()
print("\nAverage Value by Category:")
print(category_avg)

# Create calculated column
df["average"] = df["total"] / df["count"]

# Save final analyzed data
df.to_csv(FINAL_DATA_PATH, index=False)

print("Analysis completed.")

# -------------------------------
# 5. DATA VISUALIZATION
# -------------------------------
print("\nGenerating visualizations...")

sns.set(style="whitegrid")

# Line plot
plt.figure(figsize=(8, 5))
sns.lineplot(data=df, x="date", y="value", hue="category")
plt.title("Value Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Value")
plt.tight_layout()
plt.savefig(f"{IMAGE_FOLDER}/value_trend.png")
plt.show()

# Bar plot
plt.figure(figsize=(6, 4))
sns.barplot(data=df, x="category", y="value")
plt.title("Average Value by Category")
plt.xlabel("Category")
plt.ylabel("Value")
plt.tight_layout()
plt.savefig(f"{IMAGE_FOLDER}/category_comparison.png")
plt.show()

print("Visualizations saved in images folder.")

# -------------------------------
# 6. FINAL MESSAGE
# -------------------------------
print("\nPROJECT EXECUTED SUCCESSFULLY ✅")
print("Cleaned data saved to:", CLEANED_DATA_PATH)
print("Final analyzed data saved to:", FINAL_DATA_PATH)
print("Plots saved in images folder.")
