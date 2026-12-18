from pydantic import ValidationError
from data_validator.models import Customer


def valid_data(records: list[dict]) -> tuple[list[Customer], list[dict]]:
    valid_records = []
    invalid_records = []
    for record in records:
        try:
            valid = Customer.model_validate(record)
            valid_records.append(valid)
        except ValidationError as e:
            invalid_records.append({
                "record": record,
                "errors": e.errors()})
    return valid_records, invalid_records
