import argparse
from pathlib import Path

from data_validator.storage import fetch_csv, save_valid_records, save_invalid_records
from data_validator.validator import valid_data

def build_parser():
        parser = argparse.ArgumentParser(description="Validate customer records from a CSV file.")
        parser.add_argument(
        "--input",
        required=True,
        help="Takes the input CSV."
                        )
        parser.add_argument(
        "--valid-output",
        required=True,
        help="Gives valid output csv."
                        )
        parser.add_argument("--error-output",
                        required=True,
                        help="Gives error output in detail."
                        )
        return parser

def main():
    parser = build_parser()
    args = parser.parse_args()


    try:
        fetch = fetch_csv(args.input)
    except FileNotFoundError as e:
          parser.error(f"Input file not found: {args.input}")

    valid_records, invalid_records = valid_data(fetch)

    Path(args.valid_output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.error_output).parent.mkdir(parents=True, exist_ok=True)

    save_valid_records(valid_records, args.valid_output)
    save_invalid_records(invalid_records, args.error_output)

    print("Validation completed successfully!")
    print()
    print(f"Total records: {len(fetch)}")
    print(f"Valid records: {len(valid_records)}")
    print(f"Invalid records: {len(invalid_records)}")
    print()
    print(f"Valid output: {args.valid_output}")
    print(f"Error report: {args.error_output}")
    print()


if __name__ == "__main__":
        main()