import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.is_file(), "no /app/report.json found"
    try:
        return json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc


def test_report_format():
    """Success criterion 1: the output is a JSON object with exactly three keys."""
    report = load_report()
    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Success criterion 2: total_requests is the exact request-record count."""
    total_requests = load_report()["total_requests"]
    assert type(total_requests) is int, "total_requests must be an integer"
    assert total_requests == 6


def test_unique_ips():
    """Success criterion 3: unique_ips is the exact distinct-client count."""
    unique_ips = load_report()["unique_ips"]
    assert type(unique_ips) is int, "unique_ips must be an integer"
    assert unique_ips == 3


def test_top_path():
    """Success criterion 4: top_path is the most frequent request path."""
    top_path = load_report()["top_path"]
    assert isinstance(top_path, str), "top_path must be a string"
    assert top_path == "/index.html"
