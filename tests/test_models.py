import pytest
from pydantic import ValidationError

from data_validator.models import Customer

def test_models():
    entry = {
        "name" : "Rahul Sharma",
        "age" : 23,
        "email" : "rahul@gmail.com"
            }

    valid_entry = Customer.model_validate(entry)
    assert valid_entry.name == "Rahul Sharma"
    assert valid_entry.age == 23
    assert valid_entry.email == "rahul@gmail.com"

def test_negative_age():
    entry_2 ={
        "name": "Priya Patil",
        "age": -5,
        "email": "priya@gmail.com"
             }
    with pytest.raises(ValidationError):
        Customer.model_validate(entry_2)

def test_invalid_email():
    entry_3={
        "name":	"Amit Deshmukh",
        "age": 25,
        "email": "not-an-email"
            }
    with pytest.raises(ValidationError):
        Customer.model_validate(entry_3)

def test_empty_name():
    entry_4={
            "name":	"",
            "age": 25,
            "email": "r@email.com"
                }
    with pytest.raises(ValidationError):
        Customer.model_validate(entry_4)