# ===============================================================
# NETFLIX DATASET ANALYSIS PROJECT (Major Project Version)
# Author: Harish V
# ===============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------------------------------------
# 1. LOAD DATA
# ---------------------------------------------------------------
print("Loading dataset...")
df = pd.read_csv("Netflix Dataset.csv")
print("\nDataset loaded successfully!\n")

print("Preview of dataset:")
print(df.head())
print("\nColumn names in dataset:")
print(df.columns)

# ---------------------------------------------------------------
# 2. DATA CLEANING
# ---------------------------------------------------------------
print("\nCleaning dataset...")

# Normalize column names
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
df = df.drop_duplicates()

# Fill missing country
if 'country' in df.columns:
    df['country'] = df['country'].fillna('Unknown')

# Extract release_year
if 'release_date' in df.columns:
    df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
    df['release_year'] = df['release_date'].dt.year
else:
    df['release_year'] = 0

# Data type corrections
for col in ['category', 'type', 'rating', 'duration']:
    if col in df.columns:
        df[col] = df[col].astype(str)

print("Cleaning complete!")
print(f"Dataset now has {df.shape[0]} rows and {df.shape[1]} columns.\n")

# ---------------------------------------------------------------
# 3. MOVIES VS TV SHOWS
# ---------------------------------------------------------------
print("Generating Movies vs TV Shows chart...")
plt.figure(figsize=(6,4))
sns.countplot(data=df, x='category', hue='category', palette='Set2', legend=False)
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Category")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# ---------------------------------------------------------------
# 4. CONTENT TREND OVER THE YEARS
# ---------------------------------------------------------------
print("Generating content trend over years chart...")
plt.figure(figsize=(12,5))
sns.countplot(data=df, x='release_year', hue='category', palette='coolwarm')
plt.xticks(rotation=90)
plt.title("Netflix Content Added Over the Years")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.show()

# ---------------------------------------------------------------
# 5. TOP 10 COUNTRIES
# ---------------------------------------------------------------
print("Generating Top 10 Countries chart...")
top_countries = df['country'].value_counts().head(10)
plt.figure(figsize=(8,4))
sns.barplot(y=top_countries.index, x=top_countries.values, hue=top_countries.index, palette='viridis', legend=False)
plt.title("Top 10 Countries with Most Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()
plt.show()

# ---------------------------------------------------------------
# 6. STRATEGIC INSIGHTS
# ---------------------------------------------------------------
insights = """
================ STRATEGIC INSIGHTS ================

1. Movies still dominate Netflix’s catalog, though TV Shows show steady growth.
2. The United States, India, and the United Kingdom contribute most content.
3. TV content has increased notably after 2016, indicating global expansion.

=====================================================
"""

print(insights)
print("✅ Analysis complete! Charts displayed successfully.")
