# ==========================================
# CODEALPHA TASK 2
# NETFLIX DATA ANALYSIS - EDA
# ==========================================

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import chi2_contingency

# ==========================================
# 1. LOAD DATASET
# ==========================================

print("NETFLIX DATA ANALYSIS")

# Get current folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# CSV file path
file_path = os.path.join(BASE_DIR, "netflix_titles.csv")

# Output folder
output_dir = os.path.join(BASE_DIR, "output")

# Check CSV file
if not os.path.exists(file_path):
    print("Error: netflix_titles.csv file not found!")
    print("Place the CSV file in the same folder as this Python file.")
    raise SystemExit

# Read dataset
df = pd.read_csv(file_path)

print("\nDataset Loaded Successfully!")

# ==========================================
# 2. ASK MEANINGFUL QUESTIONS
# ==========================================

print("\nEDA QUESTIONS:")
print("1. How many Movies and TV Shows are available?")
print("2. Which year has the highest content releases?")
print("3. Which countries produce the most content?")
print("4. Which genres are most popular?")
print("5. Are there missing values and duplicates?")

# ==========================================
# 3. EXPLORE DATA STRUCTURE
# ==========================================

print("\nFIRST FIVE ROWS:")
print(df.head())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nDATASET INFORMATION:")
df.info()

print("\nDATA TYPES:")
print(df.dtypes)

print("\nSTATISTICAL SUMMARY:")
print(df.describe(include="all"))

# ==========================================
# 4. DATA QUALITY CHECK
# ==========================================

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Save missing value report
missing_report = df.isnull().sum().reset_index()
missing_report.columns = ["Column", "Missing_Values"]

missing_report.to_csv(
    os.path.join(output_dir, "missing_values.csv"),
    index=False
)

# ==========================================
# 5. DATA CLEANING
# ==========================================

# Remove duplicate rows
df = df.drop_duplicates().copy()

# Fill missing text values
text_columns = [
    "director", "cast", "country",
    "rating", "duration", "listed_in",
    "description"
]

for col in text_columns:
    df[col] = df[col].fillna("Unknown")

# Convert date_added into date format
df["date_added"] = pd.to_datetime(
    df["date_added"].str.strip(),
    format="mixed",
    errors="coerce"
)

print("\nDATA CLEANING COMPLETED!")

print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())

# ==========================================
# 6. MOVIES VS TV SHOWS
# ==========================================

print("\nCONTENT TYPE COUNT:")
print(df["type"].value_counts())

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="type",
    hue="type",
    legend=False
)

plt.title("Netflix Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.tight_layout()

plt.savefig(os.path.join(output_dir, "content_type.png"))
plt.show()

# ==========================================
# 7. RELEASE YEAR ANALYSIS
# ==========================================

release_counts = df["release_year"].value_counts().sort_index()

print("\nTOP 10 RELEASE YEARS:")
print(df["release_year"].value_counts().head(10))

plt.figure(figsize=(10, 5))

release_counts.tail(20).plot(kind="bar")

plt.title("Netflix Content Release Trends")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "release_year.png"))
plt.show()

# ==========================================
# 8. TOP 10 COUNTRIES
# ==========================================

country_data = df[df["country"] != "Unknown"].copy()

country_data["country"] = country_data["country"].str.split(", ")

country_data = country_data.explode("country")

top_countries = country_data["country"].value_counts().head(10)

print("\nTOP 10 COUNTRIES:")
print(top_countries)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=top_countries.values,
    y=top_countries.index
)

plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "top_countries.png"))
plt.show()

# ==========================================
# 9. TOP 10 GENRES
# ==========================================

genre_data = df[df["listed_in"] != "Unknown"].copy()

genre_data["listed_in"] = genre_data["listed_in"].str.split(", ")

genre_data = genre_data.explode("listed_in")

top_genres = genre_data["listed_in"].value_counts().head(10)

print("\nTOP 10 GENRES:")
print(top_genres)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=top_genres.values,
    y=top_genres.index
)

plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "top_genres.png"))
plt.show()

# ==========================================
# 10. CORRELATION HEATMAP
# ==========================================

df["date_added_year"] = df["date_added"].dt.year

numeric_data = df[
    ["release_year", "date_added_year"]
]

correlation = numeric_data.corr()

print("\nCORRELATION:")
print(correlation)

plt.figure(figsize=(7, 5))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Netflix Data Correlation Heatmap")

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "correlation_heatmap.png"))
plt.show()

# ==========================================
# 11. HYPOTHESIS TESTING
# ==========================================

print("\nHYPOTHESIS TESTING")

# H0: Content type and rating are independent.
# H1: Content type and rating are associated.

test_data = df[
    (df["rating"] != "Unknown") &
    (df["type"].notna())
]

contingency_table = pd.crosstab(
    test_data["type"],
    test_data["rating"]
)

chi2, p_value, dof, expected = chi2_contingency(
    contingency_table
)

print("\nChi-Square Value:", chi2)
print("P-Value:", p_value)

if p_value < 0.05:
    print("Result: Reject the null hypothesis.")
    print("Content type and rating are associated.")
else:
    print("Result: Fail to reject the null hypothesis.")
    print("No significant association was detected.")

# ==========================================
# 12. DETECT POTENTIAL OUTLIERS
# ==========================================

Q1 = df["release_year"].quantile(0.25)
Q3 = df["release_year"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["release_year"] < lower_limit) |
    (df["release_year"] > upper_limit)
]

print("\nPOTENTIAL RELEASE YEAR OUTLIERS:")
print("Number of outliers:", len(outliers))

# ==========================================
# 13. SAVE FINAL RESULTS
# ==========================================

df.to_csv(
    os.path.join(output_dir, "cleaned_netflix_data.csv"),
    index=False
)

top_genres.to_csv(
    os.path.join(output_dir, "top_genres.csv")
)

top_countries.to_csv(
    os.path.join(output_dir, "top_countries.csv")
)

# ==========================================
# 14. FINAL SUMMARY
# ==========================================

print("\n========== FINAL EDA SUMMARY ==========")

print("Total Netflix Titles:", len(df))

print("Total Movies:",
      (df["type"] == "Movie").sum())

print("Total TV Shows:",
      (df["type"] == "TV Show").sum())

print("Total Columns:", len(df.columns))

print("Total Missing Values:", df.isnull().sum().sum())

print("Total Duplicate Records:", df.duplicated().sum())

print("\nEDA ANALYSIS COMPLETED SUCCESSFULLY!")

print("Check the output folder for graphs and CSV files.")