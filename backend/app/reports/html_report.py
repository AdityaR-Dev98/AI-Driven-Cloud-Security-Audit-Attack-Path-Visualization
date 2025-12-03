import os
from jinja2 import Template

def generate_html_report(findings, summary, path="app/data/reports/security_report.html"):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open("app/reports/report_template.html") as f:
        template = Template(f.read())

    html = template.render(findings=findings, summary=summary)

    with open(path, "w") as f:
        f.write(html)

    return path
