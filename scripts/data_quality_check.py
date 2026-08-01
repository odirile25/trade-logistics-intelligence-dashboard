from extract import extract_data

df = extract_data()

print("First 5 rows:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nUnique values per column:")
for column in df.columns:
    print(f"\n{column}")
    print(df[column].unique())