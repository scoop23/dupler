import csv
import re
from utils import my_csv_to_dict , normalize_phone
from readNew import read_new
import pandas as pd
import os

def csv_to_dict(path):
    """Reads a CSV and automatically strips quotes"""
    with open(path, 'r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        items = []
        for row in reader:
            # Ensure all values are cleaned of extra quotes/spaces
            clean_row = {k: v.strip().strip('"') for k, v in row.items()}
            items.append(clean_row)
        return items

def merge_unique(csv1_path, csv2_path, output_path):
    unique_keys = set()
    name_to_phone = {}  # tracks business name → phone
    merged_rows = []

    # read csv1
    for row in csv_to_dict(csv1_path):
        phone = normalize_phone(row["Phone number"])
        name = row["Business name"].strip()
        key = (name, phone)
        unique_keys.add(key)
        name_to_phone[name] = phone
        merged_rows.append({
            "Business name": name,
            "Phone number": phone
        })

    # read csv2
    for row in csv_to_dict(csv2_path):
        phone = normalize_phone(row["Phone number"])
        name = row["Business name"].strip()
        key = (name, phone)

        if key in unique_keys:
            print(f"⚠️ Duplicate found, skipped: {name} ({phone})")
        elif name in name_to_phone and name_to_phone[name] != phone:
            print(f"❗ Conflict: {name} has different phone numbers "
                  f"({name_to_phone[name]} vs {phone}). Skipped new one.")
        else:
            unique_keys.add(key)
            name_to_phone[name] = phone
            merged_rows.append({
                "Business name": name,
                "Phone number": phone
            })
            print(f"✅ Added new: {name} ({phone})")

    # write merged file
    with open(output_path, "w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=["Business name", "Phone number"])
        writer.writeheader()
        writer.writerows(merged_rows)

        print(f"\nMerged CSV saved as {output_path}")
        print(f"Total unique businesses: {len(merged_rows)}")

def printMergedRows(mergedRows):
    print(mergedRows)

def add_unique(row , merged_rows, unique_set, name_to_phone, phone_set, accepted_rows) -> None:
    name = row["Business name"].strip()
    phone = normalize_phone(row["Phone number"])
    key = (name , phone)

    if key in unique_set:
        print(f"❗❗Duplicate Found: {name}, already inside with phone number: {name_to_phone[name]}")
    elif phone in phone_set:
        print(f"📵 Skipped: {name}, phone {phone} already exists in csv1")
    elif name in name_to_phone and name_to_phone[name] != phone:
        print(f"💔 Conflict Found: {name}, already has phone number = {name_to_phone[name]} skipped.")
    else:
        unique_set.add(key)
        name_to_phone[name] = phone
        phone_set.add(phone)
        merged_rows.append({
            "Business name" : name,
            "Phone number" : phone
        })
        accepted_rows.append({   # ✅ collect separately
            "Business name" : name,
            "Phone number" : phone
        })
        print(f"✅ Added new {name} , {phone}")


if __name__ == "__main__":
    def merge(csv1_path , csv2_path, output_path, accepted_output , read_new_path):
      name_to_phone = {}
      merged_rows = []
      unique_set = set()
      phone_set = set()
      accepted_rows = []   # ✅ only from csv2

      # Read csv1 init the current storage
      for row in my_csv_to_dict(csv1_path):
          name = row["Business name"].strip()
          phone = normalize_phone(row["Phone number"])
          key = (name , phone)

          if key not in unique_set:
              unique_set.add(key)
              name_to_phone[name] = phone
              phone_set.add(phone)
              merged_rows.append({
                  "Business name" : name,
                  "Phone number" : phone
              }) 

      # Read csv2
      if csv2_path and os.path.exists(csv2_path):
        # Read csv2
        for row in my_csv_to_dict(csv2_path):
            add_unique(row, merged_rows, unique_set, name_to_phone, phone_set, accepted_rows)

        # new data
        new_data = read_new(csv2_path)
        for row in new_data:
            add_unique(row, merged_rows, unique_set, name_to_phone, phone_set, accepted_rows)
      else:
          print("⚠️ csv2_path not provided or file does not exist. Skipping csv2 merge.")

      # new data
      new_data = read_new(read_new_path)
      for row in new_data:
          add_unique(row , merged_rows, unique_set, name_to_phone, phone_set, accepted_rows)

      # Save full merged result
      df = pd.DataFrame(merged_rows)
      df.to_excel(output_path, index=False, engine="openpyxl")
      df.to_csv("result.csv", index=False)

      # Save only accepted rows (from csv2)
      if accepted_rows:
          df_accepted = pd.DataFrame(accepted_rows)
          df_accepted.to_excel(accepted_output, index=False, engine="openpyxl")
          print(f"Accepted rows saved: {len(accepted_rows)}")
          os.startfile(accepted_output)  # ✅ auto-open accepted file (Windows only)
      else:
          print("🤧 No new accepted rows from csv2. or read_new")
          
      print(accepted_rows)
      print(f"Total unique rows : {len(merged_rows)}")


    merge('result.csv' , 'csv2.csv', 'result.xlsx', 'accepted_only.xlsx',  r"C:\Users\sebas\Downloads\google.csv")