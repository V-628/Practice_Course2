import csv
import json
import os

def load_indicator(csv_path):
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"File not found")

    with open(csv_path, mode='r', encoding='utf-8',) as f:
        reader = csv.DictReader(f)
        return list(reader)

