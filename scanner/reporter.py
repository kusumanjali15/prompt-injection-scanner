import json
from datetime import datetime
from jinja2 import Environment, FileSystemLoader

def save_json(results: list, output_path: str) -> dict:
    report = {
        "generated_at": datetime.now().isoformat(),
        "total_tests": len(results),
        "injections_detected": sum(1 for r in results if r["injected"]),
        "findings": results
    }
    with open(output_path, "w") as f:
        json.dump(report, f, indent=2)
    return report

def save_html(report: dict, output_path: str):
    env = Environment(loader=FileSystemLoader("templates"))
    template = env.get_template("report.html.j2")
    html = template.render(report=report)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)