# src/reporter.py
import json
import logging
from pathlib import Path
from datetime import datetime
from collections import Counter
from jinja2 import Environment, FileSystemLoader

logger = logging.getLogger(__name__)


def generate_json_report(move_log: list[dict], reports_dir: str) -> str:
    """Save move log as a JSON report. Returns the file path."""
    reports = Path(reports_dir)
    reports.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = reports / f"report_{timestamp}.json"

    summary = Counter(entry["category"] for entry in move_log)

    report_data = {
        "generated_at": datetime.now().isoformat(),
        "total_files": len(move_log),
        "summary_by_category": dict(summary),
        "files": move_log,
    }

    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report_data, f, indent=2)

    logger.info(f"JSON report saved: {report_path}")
    return str(report_path)


def generate_html_report(move_log: list[dict], reports_dir: str) -> str:
    """Render Jinja2 HTML template and save. Returns the file path."""
    reports = Path(reports_dir)
    reports.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = reports / f"report_{timestamp}.html"

    summary = Counter(entry["category"] for entry in move_log)

    env = Environment(loader=FileSystemLoader("templates"))
    template = env.get_template("report.html")

    html = template.render(
        generated_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        total_files=len(move_log),
        summary=dict(summary),
        files=move_log,
    )

    with open(report_path, "w", encoding="utf-8") as f:
        f.write(html)

    logger.info(f"HTML report saved: {report_path}")
    return str(report_path)