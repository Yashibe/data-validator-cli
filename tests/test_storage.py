import json
from data_validator.validator import valid_data
from data_validator.storage import save_valid_records, fetch_csv, save_invalid_records

def test_save_valid_records(tmp_path):
    sample= [
        {"name":"Rahul Sharma", "age": 23, "email":"rahul@gmail.com"},
        {"name":"Priya Patil", "age":-5, "email":"priya@gmail.com"}
            ]
    valid_records, invalid_records = valid_data(sample)
    path = tmp_path/"validrecords.csv"
    save_valid_records(valid_records, path)
    read = fetch_csv(path)
    assert len(read) == 1
    assert read[0]["name"] == "Rahul Sharma"
    assert read[0]["email"] == "rahul@gmail.com"
    assert read[0]["age"] == "23"

def test_save_invalid_records(tmp_path):
    sample = [{"name":"Priya Patil", "age":-5, "email":"priya@gmail.com"}]
    valid_records, invalid_records = valid_data(sample)
    path = tmp_path/"invalidrecords.json"
    save_invalid_records(invalid_records, path)
    with open(path, "r", encoding="utf-8") as f:
        file = json.load(f)
    assert file[0]["record"]["name"] == "Priya Patil"
    assert file[0]["errors"]
    assert file[0]["errors"][0]["loc"]== ["age"]
