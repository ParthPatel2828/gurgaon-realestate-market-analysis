import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sn

df = pd.read_csv("data.csv")

#Data Cleaning
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print(df.columns.to_list())
df = df.drop_duplicates()

#Numerical Columns Cleaning
df['price'] = df['price'].astype(str).str.replace(",", "").astype(float)
df['area'] = df['area'].astype(str).str.replace(",", "").astype(int)
df['rate_per_sqft'] = df['rate_per_sqft'].astype(str).str.replace(",", "").astype(int)


#Categorical Columns Cleaning
df['status'] = df['status'].str.strip().str.lower()
df['rera_approval'] = df["rera_approval"].str.strip().str.lower().map({"approved by rera": True, "not approved by rera": False})
df['flat_type'] = df['flat_type'].str.strip().str.lower()

df = df.drop_duplicates()

# print(df)
# print(df.info())

#Q1 Which is the costliest flat in the dataset?
costliest_flat = df.loc[df['price'].idxmax()]
print(f"Costliest flat details:\n{costliest_flat}")

#Q2 Which locality has the highest average price?
locality_avg_price = df.groupby('locality')['price'].mean().idxmax()
print(f"Locality with the highest average price: {locality_avg_price}")

# print(df.groupby('locality')['price'].mean().sort_values(ascending=False).head(20))

#Q3 Which locality has the highest rate per square foot?
locality_avg_rate = df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(f"Locality with the highest average rate per square foot: {locality_avg_rate}")

#Q4 Do ready-to-move properties cost more than under-construction properties?
ready_to_move_avg_price = df[df['status'] == 'ready to move']['price'].mean()
under_construction_avg_price = df[df['status'] == 'under construction']['price'].mean()

if ready_to_move_avg_price > under_construction_avg_price:
    print("Ready-to-move properties cost more than under-construction properties.")
else:   
   print("Under-construction properties cost more than ready-to-move properties.")

#Q5 Do RERA-approved properties command a price premium?
rera_approved_avg_price = df[df['rera_approval'] == True]['price'].mean()
non_rera_avg_price = df[df['rera_approval'] == False]['price'].mean()

if rera_approved_avg_price > non_rera_avg_price:
    print("RERA-approved properties cost more than non-RERA-approved properties.")
else:
    print("Non-RERA-approved properties cost more than RERA-approved properties.")

#Q6 How dpes area impact price?
sn.scatterplot(x = "area", y = "price", data = df)
plt.title("Area vs Price")
plt.savefig("area_vs_price.png")
# plt.show()

#Q7 Which BHK configuration is the most expensive on average?
bhk_avg_price = df.groupby('bhk_count')['price'].mean().idxmax()
print(f"BHK configuration with the highest average price: {bhk_avg_price}")

#Q8 Which property type (Apartment, Floor, Plot) is the costliest?
property_type = df.groupby("flat_type")["rate_per_sqft"].mean().idxmax()
print("Average price by property type:", property_type)

#Q9 Do certain builders or companies consistently price higher?
builder_avg_price = df.groupby('company_name')['price'].mean().sort_values(ascending=False)
print("Builders/companies with highest average prices:", builder_avg_price.head(5))

#Q10 Are larger homes always more expensive per square foot?
sn.scatterplot(x = "area", y = "rate_per_sqft", data = df)
plt.title("Area vs Rate per Square Foot")
plt.savefig("area_vs_rate_per_sqft.png")
plt.show()