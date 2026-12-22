
import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

csv_file = DATA_DIR / "practice-data.csv"
json_file = DATA_DIR / "practice-data.json"

required_columns = [
    "case_id",
    "intent",
    "requested_action",
    "role",
    "expected_decision"
]

# Verify CSV
print("CSV FILE VERIFICATION")
print("---------------------")

with open(csv_file, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    columns = reader.fieldnames
    csv_records = list(reader)

print("Columns:", columns)
print("Total records:", len(csv_records))

if columns != required_columns:
    print("ERROR: CSV columns do not match the required fields.")

elif len(csv_records) != 24:
    print("ERROR: Expected 24 records. Check your CSV file content.")

else:
    print("CSV structure verified successfully.")

# Verify JSON
print("\nJSON FILE VERIFICATION")
print("----------------------")

with open(json_file, "r", encoding="utf-8") as file:
    json_records = json.load(file)

print("Total records:", len(json_records))

if len(json_records) == 24:
    print("JSON structure verified successfully.")
else:
    print("ERROR: Expected 24 JSON records.")

print("\nVERIFICATION COMPLETED")
