import pandas as pd
# Load the raw dataset
raw_data = 'data/raw/sales_data_raw.csv'
# Start cleaning process
data = pd.read_csv(raw_data)
# Standardize column names
data.columns = [col.strip().lower().replace(' ', '_') for col in data.columns]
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
