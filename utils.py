import csv
import re

def my_csv_to_dict(path):
        items = []
        with open(path , 'r' , newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                clean_row = {k: v.strip().strip('"') for k, v in row.items()}
                items.append(clean_row)
        return items

def normalize_phone(phone):
    if not phone:
        return ""
    digits = re.sub(r"\D", "", phone)
    if len(digits) == 11 and digits.startswith("1"):
        return f"1 {digits[1:4]}-{digits[4:7]}-{digits[7:]}"
    elif len(digits) <= 7:
        print(f"💀 need number greater than 11.")
        return;
    elif len(digits) == 10:
        return f"1 {digits[0:3]}-{digits[3:6]}-{digits[6:]}"
    elif len(digits) == 15: # if it have ext 5123 something
        return f"1 {digits[0:3]}-{digits[3:6]}-{digits[6:10]}"
    elif len(digits) == 14: # if it have ext 5123 something
        return f"1 {digits[0:3]}-{digits[3:6]}-{digits[6:10]}"
    return digits