import os
from datetime import datetime, timezone

from jinja2 import Environment, FileSystemLoader, select_autoescape
from weasyprint import HTML

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

env = Environment(
    loader=FileSystemLoader(os.path.join(BASE_DIR, "templates")),
    autoescape=select_autoescape(["html", "j2"]), 
    trim_blocks=True,    
    lstrip_blocks=True,  
)
template = env.get_template("report.html.j2")

_sections: list[dict] = []


def _score_class(score: int) -> str:
    if score >= 66:
        return "high"
    if score >= 33:
        return "medium"
    return "low"


def _format_report(report: dict, checkCategory) -> str:
    comment = (report.get("comment") or "").replace("\\n", "\n")
    category = checkCategory(category=report.get("categories"))
    return f"- Category: {category}\n- Comment: {comment}"


def generate_report(ip: str, data: dict):
    from logic.engine import checkCategory

    reports = data.get("reports", [])
    report_lines = [
        _format_report(report, checkCategory)
        for report in reports[:5]  
    ]

    summary = {
        "Country": f"{data.get('countryName', '?')} ({data.get('countryCode', '?')})",
        "ISP / Domain": f"{data.get('isp', '?')} / {data.get('domain', '?')}",
        "Usage type": data.get("usageType"),
        "Total reports (30d)": data.get("totalReports"),
        "Distinct users": data.get("numDistinctUsers"),
        "Last reported": data.get("lastReportedAt"),
        "Is Tor": data.get("isTor"),
        "Is whitelisted": data.get("isWhitelisted"),
    }

    _sections.append({
        "ip": ip,
        "score": data.get("abuseConfidenceScore", 0),
        "score_class": _score_class(data.get("abuseConfidenceScore", 0)),
        "summary": summary,
        "report_lines": report_lines,
        "test": "test"
    })


def render_report():
    html = template.render(
        sections=_sections,
        generated_at=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    )

    os.makedirs(REPORTS_DIR, exist_ok=True)
    html_path = os.path.join(REPORTS_DIR, "report.html")
    pdf_path = os.path.join(REPORTS_DIR, "report.pdf")

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)

    HTML(string=html, base_url=BASE_DIR).write_pdf(pdf_path)
    print(f"Report generated: {html_path} | {pdf_path}")
