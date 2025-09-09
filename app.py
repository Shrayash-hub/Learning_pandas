import pandas as pd

# read data from a CSV file -> we can get encoding issues for which we can use encoding parameter and values like "latin1", "utf-8", "utf-16"

# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# read data from an Excel file
# df = pd.read_excel("SampleSuperstore.xlsx")

# read data from a JSON file
df = pd.read_json("sample_Data.json")

print(df)

# gcsfs -> for reading data from Google Cloud Storage
# s3fs -> for reading data from AWS S3 
# fsspec -> for reading data from Azure Blob Storage
