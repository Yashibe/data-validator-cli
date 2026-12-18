import csv
import json
from data_validator.models import Customer

def fetch_csv(filepath: str) -> list[dict]:
    with open(filepath, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)

def save_valid_records(records: list[Customer], filepath: str) -> None:
    records_list = [record.model_dump() for record in records]
    with open(filepath, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file,fieldnames= ["name", "age", "email"])
        writer.writeheader()
        writer.writerows(records_list)

def save_invalid_records(records: list[dict], filepath: str) -> None:
    with open(filepath, "w", encoding= "utf-8") as f:
        json.dump(records, f, indent=2)