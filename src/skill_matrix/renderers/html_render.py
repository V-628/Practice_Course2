import os

def render_to_html(topics, matrix, output_path="matrix.html"):
    # Создает HTML-страницу на базе маппинга

    headers_html = "".join(f"<th>{title}<th>" for title in topics.values())

    rows_html = ""
    for indicator_title, topics_data in matrix.items():
        rows_html += f"<tr><td class='indicator-title'>{indicator_title}</td>"

        for topic_id in topics.keys():
            cell = topics_data[topic_id]

            tooltip_content = ""
            if cell['evidences']:
                tooltip_content += "<div class='tooltip-cards'>"
                for ev in cell['evidences']:
                    tooltip_content += f"""
                    <div class='evidence-card'>
                        <div class='card-header'>
                            <strong>Indicator: </strong>{indicator_title}<br>
                            <strong>Course: </strong> {ev.get('course', 'Not specified')} (Student: {ev.get('actor', 'Anonymous')})
                        </div>
                        <div class='card-body'>
                            <strong>Evidence: </strong><br>
                            - Source: {ev.get('action', 'action')}<br>
                            - Link: <span class='link'>{ev.get('evidence_link', '#')}</span><br>
                            - What did do: {ev.det('summary', '')}<br>
                            - Why is it: {ev.get('why_it_fist', '')}<br>
                            - Confidence: {ev.get('confidence', '')}<br>
                            - Confirmed by: {ev.get('confirmed_by', '')}
                        </div>
                    </div>
                    """
                tooltip_content += "</div>"
            else:
                tooltip_content = "<div class='tooltip-cards'><div class='evidence-card'>Evidence is none</div></div>"
            
            