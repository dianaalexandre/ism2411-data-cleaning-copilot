import pandas as pd
# Load the raw dataset
raw_data = 'data/raw/sales_data_raw.csv'
# Define a function to load csv into data frame
def load_data(file_path: str):
    # Load csv file into a pandas dataframe 
    return pd.read_csv(file_path)
data = load_data(raw_data)
# Standardize column names to lowercase and strip spaces
def clean_column_names(df):
    df.columns = [col.strip().lower().replace(' ', '_') for col in df.columns]
    return df
data = clean_column_names(data)
# strip whitespace from product names and categories
data['prodname'] = data['prodname'].str.strip()
data['category'] = data['category'].str.strip()
# Handle missing prices and quanities 
data['price'] = pd.to_numeric(data['price'], errors='coerce')
data['qty'] = pd.to_numeric(data['qty'], errors='coerce')
data = data.dropna(subset=['price', 'qty'])
# Remove rows with negative prices or quantities
data = data[(data['price'] >= 0) & (data['qty'] >= 0)]
#write cleaned data to a new CSV file
data.to_csv('data/processed/sales_data_clean.csv', index=False)
print("Data cleaning complete. Cleaned data saved to 'data/processed/sales_data_clean.csv'.")

# Run + Test Script
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())
