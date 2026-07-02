import csv
import json
import os

def load_indicators(csv_path):
    #Считывет CSV файл с индикаторами компетенций
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"File indicators not found: {csv_path} ")

    with open(csv_path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)

def load_evidence(json_path):
    #Считывает историю цифровых следов (доказательства) из JSON
    if not os.path.exists(json_path):
        raise FileNotFoundError(f"File evidence not found: {json_path} ")

    with open(json_path, mode='r', encoding='utf-8') as f:
        return json.load(f)

