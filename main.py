import matplotlib.pyplot as plt 
import numpy as np
import pandas as pd
import seaborn as sns

# Load the data
df=pd.read_csv('data of gurgaon real Estate.csv')

# Display the first 10 rows of the DataFrame
# print(df.head(10))

# Display the shape of the DataFrame
df.shape    

# To check the columns

# print(df.columns.tolist())

df.columns=df.columns.str.lower()  # Remove any leading/trailing whitespace from column names
df.columns=df.columns.str.replace(' ', '_')  # Replace spaces with underscores in column names


# print(df.describe())  # Display summary statistics of the DataFrame

# Check for missing values in the DataFrame
missing_values = df.isnull().sum()
# print(missing_values)

# Convert Numeric columns to appropriate data types
for column in ['price', 'area', 'rate_per_sqft']:
    cleaned = df[column].astype(str).str.replace(',', '', regex=False)
    df[column] = pd.to_numeric(cleaned, errors='coerce')

df['price'] = df['price'].round().astype('Int64')
df['area'] = df['area'].round().astype('Int64')
df['rate_per_sqft'] = df['rate_per_sqft'].round().astype('Int64')

#clean the categorical columns

df["status"] = df["status"].str.strip().str.lower()
df["rera_approval"] = df["rera_approval"].str.strip().str.lower().map({'approved by rera': True, 'not approved by rera': False})

df["flat_type"] = df["flat_type"].str.strip().str.lower()

# Remove duplicate
df=df.drop_duplicates()

# Display information about the DataFrame
# print(df.info())


# [Q1]- which is the costilest flat ----

costliest_flat = df.loc[df["price"].idxmax()]

print(f"The costliest flat is a {costliest_flat['flat_type']} located in {costliest_flat['locality']} with a price of {costliest_flat['price']}. It has an area of {costliest_flat['area']} sqft and a rate per sqft of {costliest_flat['rate_per_sqft']}. The property type is {costliest_flat['property_type']} and it is built by {costliest_flat['builder_name']}. RERA approval status: {'Approved' if costliest_flat['rera_approval'] else 'Not Approved'}. It has {costliest_flat['bhk_count']} BHKs and is part of the {costliest_flat['socaity']} society, managed by {costliest_flat['company_name']}.")

# [Q2]-which locality has the highest average price

df.groupby('locality')['price'].mean().sort_values(ascending=False).head(1)
print(f"The locality with the highest average price is {df.groupby('locality')['price'].mean().sort_values(ascending=False).head(1).index[0]} with an average price of {df.groupby('locality')['price'].mean().sort_values(ascending=False).head(1).values[0]:,.2f}.")

#[Q3]-Which locality has the highest rate per square foot?

df.groupby('locality')['rate_per_sqft'].mean().sort_values(ascending=False).head(1)
print(f"The locality with the highest rate per square foot is {df.groupby('locality')['rate_per_sqft'].mean().sort_values(ascending=False).head(1).index[0]} with an average rate of {df.groupby('locality')['rate_per_sqft'].mean().sort_values(ascending=False).head(1).values[0]:,.2f}.")    

#[Q4]-Do ready-to-move properties cost more than under-construction properties?

ready_to_move_avg_price = df[df['status'] == 'ready to move']['price'].mean()
under_construction_avg_price = df[df['status'] == 'under construction']['price'].mean()

print(f"Average price of ready-to-move properties: {ready_to_move_avg_price:,.2f}")
print(f"Average price of under-construction properties: {under_construction_avg_price:,.2f}")
if ready_to_move_avg_price > under_construction_avg_price:
    print("Ready-to-move properties cost more than under-construction properties.")
else:
    print("Under-construction properties cost more than ready-to-move properties.")

# [Q5]- Which builder has the highest average price for their properties?
df.groupby('builder_name')['price'].mean().sort_values(ascending=False).head(1)
print(f"The builder with the highest average price for their properties is {df.groupby('builder_name')['price'].mean().sort_values(ascending=False).head(1).index[0]} with an average price of {df.groupby('builder_name')['price'].mean().sort_values(ascending=False).head(1).values[0]:,.2f}.")

# [Q6]-Do RERA-approved properties command a price premium?

rera_approved_avg_price=df[df['rera_approval']==True]['price'].mean()
rera_not_approved_avg_price=df[df['rera_approval']==False]['price'].mean()
if rera_approved_avg_price>rera_not_approved_avg_price:
    print(" RERA-approved properties command a price premium")
else:
    print("RERA-approved properties do not command a price premium")

# [Q7]-How does area (sqft) impact property price?

sns.scatterplot(data=df,x='area',y='price')
plt.title("Area VS Price")
# plt.show()

#[Q8]-Which BHK configuration is the most expensive based on per sqft rate?


most_expensive_bhk = df.groupby('bhk_count')['rate_per_sqft'].mean().sort_values(ascending=False).head(1)
print(f"The most expensive BHK configuration is {most_expensive_bhk.index[0]} with an average rate of {most_expensive_bhk.values[0]:,.2f}.")

#[Q9]-Which property type (Apartment, Floor, Plot) is the costliest?
df.groupby("flat_type")["price"].mean()
print(f"The costliest property type is {df.groupby('flat_type')['price'].mean().sort_values(ascending=False).head(1).index[0]} with an average price of {df.groupby('flat_type')['price'].mean().sort_values(ascending=False).head(1).values[0]:,.2f}.")

#[Q10]-Do certain builders or companies consistently price higher?
df.groupby('builder_name')['price'].mean().sort_values(ascending=False).head(5)
print(f"The top 5 builders with the highest average prices are: {', '.join(df.groupby('builder_name')['price'].mean().sort_values(ascending=False).head(5).index.tolist())}")

#[Q11]-Are larger homes always more expensive per square foot?
sns.scatterplot(x="area", y="rate_per_sqft", data=df)
plt.show()