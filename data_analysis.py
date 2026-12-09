# Module 04 - Python Data Analysis & APIs
import pandas as pd
import matplotlib.pyplot as plt
import requests

print("=== PYTHON DATA & APIs ===")

# 1. DATASET LOADING
data = {
    'Name': ['Anu', 'Binu', 'Manu', 'Anu', 'Divya', None],
    'City': ['trivandrum', 'KOLLAM', 'kayamkulam', 'trivandrum', 'Kochi', 'Kochi'],
    'Sales': [500, 1000, None, 750, 1200, 900],
    'Date': ['12-05-2026', '14-05-2026', '13-05-2026', '12-05-2026', '15-05-2026', '15-05-2026']
}
df = pd.DataFrame(data)
print("\n--- Original Data ---")
print(df)

# 2. DATA CLEANING
df = df.drop_duplicates()
df['Sales'] = df['Sales'].fillna(0)
df['Name'] = df['Name'].fillna('Unknown')
df['City'] = df['City'].str.title()
print("\n--- Cleaned Data ---")
print(df)
print("\nTotal Sales:", df['Sales'].sum())
print("Average Sales:", df['Sales'].mean())

# 3. VISUAL PLOTTING
plt.figure(figsize=(6,4))
plt.bar(df['Name'], df['Sales'], color='skyblue')
plt.title('Sales by Customer')
plt.xlabel('Customer')
plt.ylabel('Sales')
plt.show()

plt.figure(figsize=(6,4))
plt.pie(df['Sales'], labels=df['Name'], autopct='%1.1f%%')
plt.title('Sales Share')
plt.show()

# 4. REST API - JSON Data
print("\n--- API Data ---")
try:
    response = requests.get('https://jsonplaceholder.typicode.com/users/1')
    user = response.json()
    print("API User Name:", user['name'])
    print("Email:", user['email'])
    print("City:", user['address']['city'])
    print("✅ API Success!")
except Exception as e:
    print("API Error:", e)

print("\n✅ Module 04 Completed!")
