import pandas as pd

# Load the CSV
df = pd.read_csv("cleaned_data.csv")  # or your CSV filename

# Step 1: Group businesses and phones by location
grouped = df.groupby('Location')[['Business', 'Phone']].apply(lambda x: x.values.tolist()).to_dict()

# Step 2: Find the maximum number of businesses for any location
max_len = max(len(lst) for lst in grouped.values())

# Step 3: Create a new DataFrame with two columns per location: Business | Phone
formatted_data = {}
for loc, lst in grouped.items():
    # Split business and phone into two separate lists
    business_col = [item[0] for item in lst] + [""]*(max_len - len(lst))
    phone_col = [item[1] for item in lst] + [""]*(max_len - len(lst))
    formatted_data[f"{loc} - Business"] = business_col
    formatted_data[f"{loc} - Phone"] = phone_col

excel_df = pd.DataFrame(formatted_data)

# Step 4: Export to Excel
excel_df.to_excel("formatted_locations_cells.xlsx", index=False)

print("Exported to formatted_locations_cells.xlsx")
