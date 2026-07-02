import os

def render_to_html(topics, matrix, output_path="matrix.html"):
    # Создает HTML-страницу на базе маппинга

    headers_html = "".join(f"<th>{title}<th>" for title in topics.values())

    rows_html = ""
    for indicator_title, topics_data in matrix.items():
        rows_html += f"<tr><td class='indicator-title'><strong>{indicator_title}</strong></td>"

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
                            - What did do: {ev.get('summary', '')}<br>
                            - Why is it: {ev.get('why_it_fist', '')}<br>
                            - Confidence: {ev.get('confidence', '')}<br>
                            - Confirmed by: {ev.get('confirmed_by', '')}
                        </div>
                    </div>
                    """
                tooltip_content += "</div>"
            else:
                tooltip_content = "<div class='tooltip-cards'><div class='evidence-card'>Evidence is none</div></div>"
            
            rows_html += f"""
            <td class="matrix-cell {cell['css_class']}">
                {cell['status_text']}
                <div class="tooltip-container">{tooltip_content}</div>
            </td>
            """
            rows_html += "</tr>"
    html_template = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{padding: 20px; }}
            table {{border-collapse: collapse; width: 100%; }}
            th, td {{border: 1px solid #ccc; padding: 12px; position: relative; }}
            .empty {{ color: gray; }} .weak {{ color:orange;}} .filled {{color:green; }}
            .tooltip-container {{ display: none; position: absolute; background: white; border:1 px solid #000; padding:10px; whdth: 350px; z-index: 10; font-weight: normal; }}
            .matrix-cell:hover .tooltip-container {{display: block; }}
            .card-header {{border-bottom:1px dashed #ccc; padding-bottom:5px; margin-bottom: 5px; color: black; }}
            .card_body {{color: #cc0033; }}
            .card-body strong {{color: #333;}}
        </style>
    </head>
    <body>
        <h2>Skill-Matrix module(MVP)</h2>
        <table><thead><tr><th>Indicator competition</th>{headers_html}</tr><thead><tbody>{rows_html}<tbody></table>
    </body>
    </html>
    """

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_template)
    print(f"Visualization saved succsessfully in : {os.path.abspath(output_path)}")
