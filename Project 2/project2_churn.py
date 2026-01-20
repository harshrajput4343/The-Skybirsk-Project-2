import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output directory for plots
output_dir = "Project 2/churn_output"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

file_path = "Project 2/WA_Fn-UseC_-Telco-Customer-Churn.csv"
print(f"Reading {file_path}...")

try:
    df = pd.read_csv(file_path)
    
    print("1. Data Understanding")
    print(df.info())
    
    # Converting TotalCharges to numeric, coercing errors to NaN
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    
    print("\nMissing values after coercion:")
    print(df.isnull().sum())
    
    # Fill missing TotalCharges with mean or drop (very few usually)
    df.dropna(subset=['TotalCharges'], inplace=True)
    
    print("\n2. Feature Engineering")
    # Tenure Groups
    labels = ["{0} - {1}".format(i, i + 11) for i in range(1, 72, 12)]
    df['TenureGroup'] = pd.cut(df.tenure, range(1, 80, 12), right=False, labels=labels)
    
    # Churn to Binary
    df['Churn'] = df['Churn'].apply(lambda x: 1 if x == 'Yes' else 0)
    
    print("Added TenureGroup and converted Churn to binary.")
    
    print("\n3. Visualizations")
    
    # Churn by Tenure Group
    plt.figure(figsize=(10,6))
    sns.countplot(data=df, x='TenureGroup', hue='Churn')
    plt.title('Churn by Tenure Group')
    plt.savefig(f"{output_dir}/churn_by_tenure.png")
    plt.close()
    print("Saved churn_by_tenure.png")
    
    # Correlation Heatmap
    # Select only numeric columns for correlation
    numeric_df = df.select_dtypes(include=['number'])
    plt.figure(figsize=(12, 8))
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')
    plt.title('Correlation Heatmap')
    plt.savefig(f"{output_dir}/churn_correlation.png")
    plt.close()
    print("Saved churn_correlation.png")
    
    # Monthly Charges Density
    plt.figure(figsize=(10,6))
    sns.kdeplot(df[df['Churn'] == 0]['MonthlyCharges'], color='green', fill=True, label='No Churn')
    sns.kdeplot(df[df['Churn'] == 1]['MonthlyCharges'], color='red', fill=True, label='Churn')
    plt.title('Monthly Charges Density by Churn')
    plt.legend()
    plt.savefig(f"{output_dir}/monthly_charges_density.png")
    plt.close()
    print("Saved monthly_charges_density.png")

    print("Churn Analysis Complete.")

except Exception as e:
    print(f"Error processing Churn data: {e}")
