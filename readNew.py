from utils import normalize_phone, my_csv_to_dict
import csv

def read_new(csv_path):
  # new_header = ["Business name" , "Phone number"]
  new_data = []
  # the '\' splits the lines for readability
  with open(csv_path , "r" , newline="" , encoding="utf-8") as infile:
  # you can open 2 files at once
    reader = csv.reader(infile) # reader to get the data
    # writer = csv.writer(outfile) # basically get the data and rewrite it with the new_header

    next(reader) # skips the first row

    # writer.writerow(new_header)
    # new_data.append(new_header)

    for row in reader:
      if row[0].strip() == "":
        continue
      else:
        normalized_number = normalize_phone(row[1])
        # writer.writerow([row[0] , normalized_number])
        new_data.append({ 
          "Business name" : row[0] , 
          "Phone number" : normalized_number
        })

    return new_data

# if __name__ == "__main__":
#   new_data = read_new('./csv/google.csv')
  
#INSERT NEW DATA FROM AN UNSTRUCTURED CSV LIKE WHEN YOU DOWNLOAD A CSV FROM THE DATA SCRAPER
