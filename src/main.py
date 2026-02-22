import os
import logging
from datetime import datetime
import argparse


# Configure logging
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def extract(input_path):
    logging.info(f"Extracting data from {input_path}")
    if not os.path.exists(input_path):
        logging.error("Input file does not exist")
        raise FileNotFoundError("Input file not found")

    with open(input_path, "r") as f:
        data = f.read().splitlines()

    return data


def transform(data):
    logging.info("Transforming data")
    transformed = []
    for row in data:
        try:
            name, age, salary = row.split(",")
            if int(age) > 30:
                transformed.append(f"{name},{age},{salary}")
        except Exception as e:
            logging.error(f"Error processing row {row}: {e}")
    return transformed


def load(data):
    logging.info("Loading data")
    os.makedirs("data", exist_ok=True)
    os.makedirs("logs", exist_ok=True)

    output_path = "data/output.csv"

    with open(output_path, "w") as f:
        for row in data:
            f.write(row + "\n")

    logging.info(f"Data saved to {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Simple ETL Pipeline")
    parser.add_argument(
        "--input",
        required=True,
        help="Path to input CSV file"
    )
    args = parser.parse_args()

    logging.info("Pipeline started")

    input_path = args.input
    data = extract(input_path)

    transformed = transform(data)
    load(transformed)

    logging.info("Pipeline finished")

if __name__ == "__main__":
    main()