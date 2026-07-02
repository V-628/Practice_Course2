import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.skill_matrix.loaders.file_loader import load_indicators, load_evidence
from src.skill_matrix.mappers.matrix_mapper import buil_matrix_data

def main():
    print('Test start Skill_matrix core')
    # Пути к демонстрационным файлам
    csv_path = "data/examples/indicators.csv"
    json_path = "data/examples/evidence.json"

    print(f'Load data from {csv_path}')
    print(f'Load data from {json_path}')

    # Тест загрузчиков
    try:
        indicators = load_indicators(csv_path)
        evidances = load_evidences(json_path)
        print(f"Succsesfull loading indicators: {len(indicators)}")
        print(f"Succsesfull loading evidence: {len(evidence)}")
    except Exception as e:
        print(f"Loading error: {e}")
        return


    


