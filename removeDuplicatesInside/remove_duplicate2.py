# import pandas as pd

# # List of locations in order
# locations = [
#     "Byward Market", "Alta Vista", "Orleans", "Old Ottawa South",
#     "Carson Meadows", "Stittsville", "Barrhaven", "Kanata",
#     "Nepean", "Cumberland", "Rideau", "West Carleton",
#     "Ottawa", "The Glebe", "Preston Street", "LeBreton Flats",
#     "Forbes", "Old Ottawa East"
# ]

# # Load your CSV
# df = pd.read_csv("mycsv.csv", header=None)

# # Step 1: Remove completely empty columns
# df = df.dropna(axis=1, how='all')

# # Step 2: Flatten the dataframe into rows of [Business, Phone]
# records = []
# for idx, row in enumerate(df.itertuples(index=False)):
#     if idx < len(locations):
#         location = locations[idx]
#     else:
#         location = "Unknown"  # or leave blank
            
#     # Iterate through the row in pairs: Business, Phone
#     for i in range(0, len(row), 2):
#         business = row[i]
#         phone = row[i+1] if i+1 < len(row) else ""
        
#         if pd.notna(business):  # Only add if business exists
#             records.append([location, business.strip(), str(phone).strip()])

# # Step 3: Create DataFrame
# cleaned_df = pd.DataFrame(records, columns=['Location', 'Business', 'Phone'])

# # Step 4: Drop exact duplicates (same location + business + phone)
# cleaned_df = cleaned_df.drop_duplicates()

# # Step 5: Optional: sort by Location
# cleaned_df = cleaned_df.sort_values(by='Location')

# # Step 6: Save to CSV
# cleaned_df.to_csv("cleaned_data.csv", index=False, sep="|")

# print(cleaned_df.head(20))

# --------------------------------------------------------------------------------------------------
# import pandas as pd

# # Load CSV without headers
# df = pd.read_csv("csv.csv", header=None)

# # Step 1: Extract first row as locations, skip empty strings
# locations_row = df.iloc[0]
# locations = [str(loc).strip() for loc in locations_row if pd.notna(loc) and loc.strip() != ""]

# # Step 2: Remove first row (locations) from df
# df = df.iloc[1:]

# # Step 3: Flatten businesses + phones and map to locations
# records = []
# for idx, row in df.iterrows():
#     # Filter out empty cells
#     row_values = [str(cell).strip() for cell in row if pd.notna(cell) and str(cell).strip() != ""]
    
#     loc_idx = 0
#     for i in range(0, len(row_values), 2):  # business + phone
#         business = row_values[i]
#         phone = row_values[i+1] if i+1 < len(row_values) else ""
#         location = locations[loc_idx % len(locations)]  # cycle locations if needed
#         records.append([location, business, phone])
#         loc_idx += 1

# # Step 4: Create DataFrame and drop duplicates
# cleaned_df = pd.DataFrame(records, columns=['Location', 'Business', 'Phone'])
# cleaned_df = cleaned_df.drop_duplicates()

# # Step 5: Save to CSV
# cleaned_df.to_csv("cleaned_data.csv", index=False, sep=",")
# # Count number of entries for Ottawa
# ottawa_count = cleaned_df[cleaned_df['Location'].str.contains("Ottawa", case=False)].shape[0]

# print(f"Number of entries in Ottawa: {ottawa_count}")

# print(cleaned_df.head(20))

# SPITS OUT CLEANED DATA (NO DUPLICATES) FROM THE CSV.CSV WHICH IS UNSTRUCTURED CSV
# DOESNT GROUP THEM TO LOCATIONS sWHICH IS A NONO!


import pandas as pd

df = pd.read_csv("./csvs/wide.csv", header=None)

# Step 1: Extract locations (every 2 columns in first row, skipping empty)
locations = [str(df.iloc[0, col]).strip() for col in range(0, df.shape[1], 2) if str(df.iloc[0, col]).strip() != ""]

# Step 2: Remove first row (headers)
df = df.iloc[1:]

excel_data = {}
max_rows = 0

for loc_idx, loc in enumerate(locations):
    business_col = loc_idx * 2
    phone_col = loc_idx * 2 + 1

    if business_col < df.shape[1] and phone_col < df.shape[1]:
        pairs = df.iloc[:, [business_col, phone_col]].copy()

        # --- FIX: if first phone looks like a number but business is NaN, shift down ---
        if pd.notna(pairs.iloc[0, 1]) and pd.isna(pairs.iloc[0, 0]):
            pairs.iloc[:, 1] = pairs.iloc[:, 1].shift(1)

        pairs = pairs.dropna(how="all")
        pairs = pairs.values.tolist()

        businesses = []
        phones = []
        seen = set()

        for b, p in pairs:
            b = str(b).strip() if pd.notna(b) else ""
            p = str(p).strip() if pd.notna(p) else ""
            if b and b not in seen:
                businesses.append(b)
                phones.append(p)
                seen.add(b)
    else:
        continue

    if len(phones) < len(businesses):
        phones.extend([""] * (len(businesses) - len(phones)))

    max_rows = max(max_rows, len(businesses))

    excel_data[f"{loc} Business"] = businesses
    excel_data[f"{loc} Phone"] = phones

# Step 4: Fill shorter columns
for key in excel_data:
    if len(excel_data[key]) < max_rows:
        excel_data[key].extend([""] * (max_rows - len(excel_data[key])))

excel_df = pd.DataFrame(excel_data)
excel_df.to_excel("grouped_locations_unique.xlsx", index=False)

print("Saved grouped_locations_unique.xlsx successfully.")


# SPITS OUT CLEANED NON DUPLICATED DATA HOPEFULLY 