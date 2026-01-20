import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output directory for plots
output_dir = "Project 2/netflix_output"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

file_path = "Project 2/netflix_titles.csv"
print(f"Reading {file_path}...")

try:
    df = pd.read_csv(file_path)
    
    print("1. Data Understanding")
    print(df.info())
    print(df.head())
    
    print("\n2. Data Cleaning")
    # Missing values
    print("Missing values before cleaning:")
    print(df.isnull().sum())
    
    # Handling missing values
    df['director'].fillna('No Director', inplace=True)
    df['cast'].fillna('No Cast', inplace=True)
    df['country'].fillna('Country Unavailable', inplace=True)
    df['rating'].fillna(df['rating'].mode()[0], inplace=True)
    
    # Drop rows with missing dates as we might need them for timeline analysis, or just fill
    df.dropna(subset=['date_added'], inplace=True)
    
    print("\nMissing values after cleaning:")
    print(df.isnull().sum())
    
    # Date conversion
    df['date_added'] = pd.to_datetime(df['date_added'].str.strip(), format='mixed', errors='coerce')
    df['year_added'] = df['date_added'].dt.year
    
    print("\n3. Visualizations")
    
    # Content Type Distribution
    plt.figure(figsize=(6, 6))
    df['type'].value_counts().plot(kind='pie', autopct='%1.1f%%', colors=['#E50914', '#221F1F'])
    plt.title('Distribution of Content Type on Netflix')
    plt.ylabel('')
    plt.savefig(f"{output_dir}/content_distribution.png")
    plt.close()
    print("Saved content_distribution.png")
    
    # Output of Ratings
    plt.figure(figsize=(10, 6))
    sns.countplot(x='rating', data=df, order=df['rating'].value_counts().index)
    plt.title('Count of Ratings')
    plt.xticks(rotation=45)
    plt.savefig(f"{output_dir}/ratings_count.png")
    plt.close()
    print("Saved ratings_count.png")
    
    # Content Added Over Years
    plt.figure(figsize=(10, 6))
    df_years = df['year_added'].value_counts().sort_index()
    sns.lineplot(x=df_years.index, y=df_years.values)
    plt.title('Content Added Over the Years')
    plt.xlabel('Year')
    plt.ylabel('Count')
    plt.savefig(f"{output_dir}/content_over_years.png")
    plt.close()
    print("Saved content_over_years.png")
    
    print("Netflix Analysis Complete.")

except Exception as e:
    print(f"Error processing Netflix data: {e}")
