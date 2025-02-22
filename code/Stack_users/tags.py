import pandas as pd
import requests
import time
import tqdm
import csv
import os

# Input file path (Excel) and output file path (CSV)
input_excel_path = "/Users/sandeepsharma/Downloads/combined_data.csv"  # Change this to your file path
output_csv_path = "/mnt/data/output_tags.csv"  # File will be available for download

# Load Excel file and extract user IDs column
df = pd.read_excel(input_excel_path)

# Ensure the column name matches your Excel sheet (e.g., 'user_id')
if "user_id" not in df.columns:
    raise ValueError("Column 'user_id' not found in the Excel file. Check the column name.")

# Check if the output file exists to decide whether to write headers
file_exists = os.path.isfile(output_csv_path)

# Open CSV file in append mode
with open(output_csv_path, mode='a', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)

    # Write header only if the file is new
    if not file_exists:
        writer.writerow(["user_id", "collective_tags"])  # CSV Headers

    # Loop through each user_id
    for user_id in tqdm.tqdm(df["user_id"]):
        if user_id>10:
            break
        
        api_url = f"https://api.stackexchange.com/2.3/users/{uid}?site=stackoverflow"
        
        try:
            response = requests.get(api_url)
            time.sleep(1)  # To avoid hitting API rate limits

            if response.status_code == 200:
                data = response.json()
                
                # Extract collective tags if available
                try:
                    tags = data["items"][0]["collectives"][0]["collective"]["tags"]
                except (KeyError, IndexError):
                    tags = []

                # Append the result as a new row in CSV
                writer.writerow([uid, ", ".join(tags) if tags else "No Tags Found"])

            else:
                writer.writerow([uid, "API Request Failed"])

        except Exception as e:
            writer.writerow([uid, f"Error: {str(e)}"])