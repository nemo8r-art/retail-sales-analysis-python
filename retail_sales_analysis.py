# 1 
import pandas as pd
data = {
    "Product": ["Laptop", "Mouse", "Desk", "Monitor", "Chair", "Keyboard", "Bookshelf", "Headphones"],
    "Category": ["Electronics", "Electronics", "Furniture", "Electronics", "Furniture", "Electronics", "Furniture", "Electronics"],
    "Price": [900, 25, 250, 300, 150, 60, 120, 80], 
    "Quantity": [2, 10, 1, 4, 3, 6, 2, 5]
}

df = pd.DataFrame(data)

#2 
df["Revenue"] = (df["Price"] * df["Quantity"])

#3
total_revenue = df["Revenue"].sum()
avg_revenue = df["Revenue"].mean()
highest_revenue = df["Revenue"].max()
category_revenue = df.groupby("Category")["Revenue"].sum()

print("\n--- RETAIL SALES ANALYSIS ---")
print("Total Revenue:", total_revenue)
print("Average Revenue:", avg_revenue)
print("Highest Revenue:", highest_revenue)

print("\nRevenue by Category:")
print(category_revenue)
print("\nProducts Ranked by Revenue:")
print(df.sort_values(by="Revenue", ascending=False))