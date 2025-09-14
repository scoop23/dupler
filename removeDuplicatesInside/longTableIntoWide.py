# import pandas as pd

# # Read your original CSV
# df = pd.read_csv("smsdaily.csv")

# # Dictionary to store grouped DataFrames per location
# location_groups = {}

# # Process each location separately
# for location, group in df.groupby("Location Scraped"):
#     group = group[["Business name", "Phone number"]].reset_index(drop=True)

#     # Pair businesses
#     rows = []
#     for i in range(0, len(group), 2):
#         row = []
#         if i < len(group):
#             row.extend([group.at[i, "Business name"], group.at[i, "Phone number"]])
#         else:
#             row.extend(["", ""])
#         if i+1 < len(group):
#             row.extend([group.at[i+1, "Business name"], group.at[i+1, "Phone number"]])
#         else:
#             row.extend(["", ""])
#         rows.append(row)

#     # Make new DataFrame for this location
#     out_df = pd.DataFrame(rows, columns=[
#         f"{location} Business", f"{location} Phone",
#         f"{location} Business", f"{location} Phone"
#     ])

#     location_groups[location] = out_df

# # Concatenate all locations side by side
# final_df = pd.concat(location_groups.values(), axis=1)

# # Save to CSV
# final_df.to_csv("grouped_locations.csv", index=False)
# final_df.to_excel("grouped_locations_unique.xlsx", index=False)
# print("✅ Done! Saved as grouped_locations.csv")
# ==--------------------------------

import pandas as pd

# Read your original CSV
df = pd.read_csv("./csv/smsdaily.csv")

# Dictionary to store grouped DataFrames per location
location_groups = {}

# Process each location separately
for location, group in df.groupby("Location Scraped"):
    group = group[["Business name", "Phone number"]].drop_duplicates()
    group = group.reset_index(drop=True)

    # Rename columns to include location
    group.columns = [f"{location} Business", f"{location} Phone"]

    location_groups[location] = group

# Concatenate all locations side by side
final_df = pd.concat(location_groups.values(), axis=1)

# Save to CSV
final_df.to_csv("grouped_locations.csv", index=False)
final_df.to_excel("grouped_locations_unique.xlsx", index=False)
print("✅ Done! Saved as grouped_locations.csv")
# CAN CONVERT LONG TABLE INTO LOCATION : 2 COLUMNS = BUSINESS AND PHONE