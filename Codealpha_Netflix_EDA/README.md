Netflix Data Analysis – Exploratory Data Analysis (EDA)

Project Overview

This project focuses on Exploratory Data Analysis (EDA) of the Netflix Movies and TV Shows dataset using Python.

The main objective is to analyze Netflix content, identify trends, discover patterns, and understand the distribution of movies and TV shows.

Objectives

- Explore the Netflix dataset.
- Understand dataset structure and data types.
- Identify missing values and duplicate records.
- Analyze movies and TV shows.
- Find the most popular countries and genres.
- Identify content release trends.
- Perform statistical hypothesis testing.
- Visualize data using charts and graphs.

Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- VS Code

Dataset

Dataset Name: Netflix Movies and TV Shows

Source: Kaggle

Dataset Link: https://www.kaggle.com/datasets/shivamb/netflix-shows

Project Structure

CodeAlpha_Netflix_EDA/
│
├── netflix_eda.py
├── netflix_titles.csv
├── requirements.txt
├── README.md
│
└── output/
    ├── content_type.png
    ├── release_year.png
    ├── top_countries.png
    ├── top_genres.png
    ├── correlation_heatmap.png
    ├── missing_values.csv
    ├── top_genres.csv
    ├── top_countries.csv
    └── cleaned_netflix_data.csv

Analysis Performed

1. Dataset exploration
2. Missing value analysis
3. Duplicate record detection
4. Data cleaning
5. Movies vs TV Shows analysis
6. Release year analysis
7. Country-wise content analysis
8. Genre analysis
9. Correlation heatmap
10. Chi-square hypothesis testing
11. Outlier detection

How to Run the Project

Step 1: Install Python.

Step 2: Install required libraries.

pip install -r requirements.txt

Step 3: Place "netflix_titles.csv" in the project folder.

Step 4: Run the Python file.

python netflix_eda.py

Step 5: Check the output folder for generated graphs and CSV files.

Output

The project generates:

- Content type comparison chart
- Release year analysis chart
- Top 10 countries chart
- Top 10 genres chart
- Correlation heatmap
- Missing values report
- Cleaned Netflix dataset

Conclusion

This project helps understand Netflix content distribution, release trends, popular genres, and country-wise content production through Exploratory Data Analysis.

Author

Created as part of CodeAlpha Internship – Task 2: Exploratory Data Analysis (EDA).