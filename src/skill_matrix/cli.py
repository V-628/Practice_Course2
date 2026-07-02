import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.skill_matrix.loaders.file_loader import load_indicators, load_evidence
from src.skill_matrix.mappers.matrix_mapper import buil_matrix_data

def main():
    print('Test start Skill_matrix core')

    csv_path = "data/examples/indicators.csv"
    json_path = "data/examples/evidence.json"

    print(f'Load data from {csv_path}')
    print(f'Load data from {json_path}')

    
