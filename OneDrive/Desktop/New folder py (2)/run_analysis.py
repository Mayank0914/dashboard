import pandas as pd
import numpy as np

np.random.seed(42)
products = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']
n_products = len(products)

data = {
    'Product': products,
    'Sales_Price_Per_Unit': np.random.uniform(50, 200, n_products).round(2),
    'Number_of_Products_Sold': np.random.randint(100, 1000, n_products),
    'Cost_Per_Unit': np.random.uniform(20, 100, n_products).round(2)
}

df = pd.DataFrame(data)

df['Total_Sales'] = df['Sales_Price_Per_Unit'] * df['Number_of_Products_Sold']
df['Total_Cost'] = df['Cost_Per_Unit'] * df['Number_of_Products_Sold']
df['Profit'] = df['Total_Sales'] - df['Total_Cost']
df['Profit_Margin_%'] = ((df['Profit'] / df['Total_Sales']) * 100).round(2)

out_path = 'profit_analysis_results.csv'
df.to_csv(out_path, index=False)
print(f"Wrote {out_path}")
