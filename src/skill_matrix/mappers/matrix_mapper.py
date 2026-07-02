def build_matrix_data(indicators, evidences):
    topics = {}
    for ind in indicators:
        topics[ind['topic_or_course_id']] = ind['topic_or_course_title']

    indicator_titles = sorted(list(set(i['indicator_title'] for i in indicators)))

    matrix = {}
    for title in indicator_titles:
        matrix[title] = {}
        for topic_id in topics.keys():
            # Находим все id индикаторов, соответсвующие заданному названию
            allowed_ids = [i['indicator_id'] for i in indicators if i['indicator_title'] == title]

            # Ищем доказательсва для  данной ячейки (тема х навык)
            cell_evidences = [
                ev for ev in evidences
                if ev['topic_id'] == topic_id and ev['proposed_indicator_id'] in allowed_ids
            ]

            # Логика определения статуса ячейки
            if not cell_evidences:
                status, css_class = "[Пробел]", "[Empty]"
            elif len(cell_evidences) == 1 and cell_evidences[0]['confidence'].lower() == "Низкая" and "Наставник" not in cell_evidences[0]['confirmed_by'].lower():
                status, css_class = "[1 слабое]", "weak"
            else:
                status, css_class = f"[{len(cell_evidences)} свид.]", "filled"

            matrix[title][topic_id] = {
                "status_text": status,
                "css_class": css_class,
                "evidences": cell_evidences
            }
    return topics, matrix
