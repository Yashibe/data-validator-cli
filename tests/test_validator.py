from data_validator.validator import valid_data

def test_validator():
    sample =[
        {"name":"Rahul Sharma", "age": 23, "email":"rahul@gmail.com"},
        {"name":"Priya Patil", "age":-5, "email":"priya@gmail.com"}
            ]
    valid_records, invalid_records = valid_data(sample)
    assert len(valid_records) == 1
    assert len(invalid_records) == 1
    assert invalid_records[0]["record"]["name"] == "Priya Patil"