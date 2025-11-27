import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def load_data(filepath):
    try:
        # Try reading with default settings
        df = pd.read_csv(filepath)
        print("Data loaded successfully.")
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def clean_data(df):
    if df is None:
        return None
    
    # Strip leading spaces from column names
    df.columns = df.columns.str.strip()
    
    # Drop rows with missing values
    df.dropna(inplace=True)
    
    # Convert Date to datetime
    df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
    
    # Convert Frequency to categorical if needed, but string is fine for now
    
    print("Data cleaned successfully.")
    return df

def analyze_data(df):
    if df is None:
        return
    
    # Summary statistics
    print("\nSummary Statistics:")
    print(df.describe())
    
    # Unemployment Rate Distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Estimated Unemployment Rate (%)'], kde=True)
    plt.title('Distribution of Unemployment Rate')
    plt.xlabel('Unemployment Rate (%)')
    plt.savefig('static/images/unemployment_dist.png')
    plt.close()
    
    # Average Unemployment Rate by State
    plt.figure(figsize=(12, 8))
    state_avg = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean().sort_values()
    sns.barplot(x=state_avg.values, y=state_avg.index)
    plt.title('Average Unemployment Rate by State')
    plt.xlabel('Average Unemployment Rate (%)')
    plt.savefig('static/images/state_avg_unemployment.png')
    plt.close()
    
    # Unemployment Rate Over Time
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=df, x='Date', y='Estimated Unemployment Rate (%)', hue='Area')
    plt.title('Unemployment Rate Over Time')
    plt.xticks(rotation=45)
    plt.savefig('static/images/unemployment_over_time.png')
    plt.close()
    
    print("Plots saved to static/images/")

def covid_analysis(df):
    if df is None:
        return

    # Define Covid period (March 2020 onwards)
    covid_start = pd.to_datetime('2020-03-01')
    
    df['Period'] = df['Date'].apply(lambda x: 'Covid' if x >= covid_start else 'Pre-Covid')
    
    # Compare average unemployment rate
    avg_unemployment = df.groupby('Period')['Estimated Unemployment Rate (%)'].mean()
    print("\nAverage Unemployment Rate by Period:")
    print(avg_unemployment)
    
    # Visualize comparison
    plt.figure(figsize=(8, 6))
    sns.barplot(x=avg_unemployment.index, y=avg_unemployment.values)
    plt.title('Average Unemployment Rate: Pre-Covid vs Covid')
    plt.ylabel('Average Unemployment Rate (%)')
    plt.savefig('static/images/covid_comparison.png')
    plt.close()
    
    # Time series with Covid marker
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=df, x='Date', y='Estimated Unemployment Rate (%)', hue='Area')
    plt.axvline(x=covid_start, color='r', linestyle='--', label='Covid Start (March 2020)')
    plt.title('Unemployment Rate Over Time with Covid Marker')
    plt.legend()
    plt.savefig('static/images/unemployment_covid_timeline.png')
    plt.close()
    
    print("Covid analysis plots saved.")

if __name__ == "__main__":
    filepath = "Unemployment in India.csv"
    df = load_data(filepath)
    df = clean_data(df)
    analyze_data(df)
    covid_analysis(df)
