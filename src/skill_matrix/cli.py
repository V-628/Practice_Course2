import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.skill_matrix.loaders.file_loader import load_indicators, load_evidence
from src.skill_matrix.mappers.matrix_mapper import build_matrix_data
from src.skill_matrix.renderers.html_renderer import render_to_html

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
        evidences = load_evidence(json_path)
        print(f"Succsesfull loading indicators: {len(indicators)}")
        print(f"Succsesfull loading evidence: {len(evidences)}")
    except Exception as e:
        print(f"Loading error: {e}")
        return

    print("Data grouping")
    topics, matrix = build_matrix_data(indicators, evidences)

    print("Result mapping")
    for indicator_title, topics_data in matrix.items():
        print(f"Skill: {indicator_title}")
        for topic_id, cell in topics_data.items():
            topic_title = topics[topic_id]
            print(f"| Topic: {topic_title} | Status: {cell['status_text']} | Evidence: {len(cell['evidences'])}")

    print("Generating HTML Visualization. Wait pls")
    render_to_html(topics, matrix, "matrix.html")

if __name__ == "__main__":
    main()



    


