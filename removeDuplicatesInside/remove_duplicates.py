# import pandas as pd

# # Load CSV without headers
# df = pd.read_csv("mycsv.csv", header=None)

# # The first column is Location
# locations = df.iloc[:, 0]

# # Everything else are business names and phones
# data = df.iloc[:, 1:]

# records = []

# for row_idx in range(len(df)):
#     location = locations[row_idx]
#     row = data.iloc[row_idx].dropna().tolist()
    
#     # Iterate over the row two by two (business, phone)
#     for i in range(0, len(row), 2):
#         business = row[i]
#         phone = row[i+1] if i+1 < len(row) else None
#         records.append({
#             "Location": location,
#             "Business Name": business,
#             "Phone Number": phone
#         })

# tidy_df = pd.DataFrame(records)

# # Optional: fill missing locations if needed
# tidy_df['Location'] = tidy_df['Location'].fillna(method='ffill')

# # Remove duplicates based on Business Name and Phone Number
# tidy_df = tidy_df.drop_duplicates(subset=['Business Name', 'Phone Number'], keep='first')

# # Reset the index
# tidy_df = tidy_df.reset_index(drop=True)

# tidy_df.to_excel("hey.xlsx" , index=False)

# print(tidy_df)


import pandas as pd

# Load CSV without headers
df = pd.read_csv("./csvs/wide.csv", header=None)

# Step 1: Extract locations (every 2 columns in first row, skipping empty)
locations = [str(df.iloc[0, col]).strip() for col in range(0, df.shape[1], 2) if str(df.iloc[0, col]).strip() != ""]

# Step 2: Remove first row
df = df.iloc[1:]

# Step 3: Flatten into rows
rows = []
for loc_idx, loc in enumerate(locations):
    business_col = loc_idx * 2
    phone_col = loc_idx * 2 + 1
    
    if business_col < df.shape[1] and phone_col < df.shape[1]:
        businesses = df.iloc[:, business_col].dropna().astype(str).str.strip()
        phones = df.iloc[:, phone_col].dropna().astype(str).str.strip()
        
        for b, p in zip(businesses, phones):
            rows.append([loc, b, p])

# Step 4: Create DataFrame in long format
long_df = pd.DataFrame(rows, columns=["Location", "Business", "Phone"])

# Step 5: Drop duplicates globally (same business + phone, keep first location)
long_df = long_df.drop_duplicates(subset=["Business", "Phone"])

# Step 6: Save to Excel
long_df.to_excel("grouped_locations_unique_from_csv.xlsx", index=False)

print("Saved grouped_locations_unique.xlsx successfully.")

