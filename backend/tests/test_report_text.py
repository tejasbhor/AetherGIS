"""Check the text a reader sees in generated satellite reports."""
from html import escape
from html.parser import HTMLParser

from backend.app.services.report_service import generate_html_report


class ReadableText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.chunks = []

    def handle_data(self, data):
        self.chunks.append(data)


def test_user_labels_and_diagnostics_remain_text():
    label = "Coast <West> & O'Brien"
    report = generate_html_report(
        "A&B",
        {
            "layer_id": label,
            "data_source": "A & B",
            "status": "pending",
            "bbox": ["<west>", 0, 1, 2],
            "time_start": "unknown <date>",
            "error": "No frames <yet>",
            "frames": [{"model_used": "Flow <v2>"}],
        },
        alerts=[{"description": "Clouds <sea> & land", "severity": "high"}],
        trajectories=[{"id": "North <one>"}],
        consistency_issues=[{"issue": "Gap <two>"}],
    )
    reader = ReadableText()
    reader.feed(report)
    visible = "".join(reader.chunks)
    for value in (label, "A&B", "A & B", "<west>", "unknown <date>", "No frames <yet>",
                  "Flow <v2>", "Clouds <sea> & land", "North <one>", "Gap <two>"):
        assert escape(value) in report
        assert value not in report
        assert value in visible
    assert "HIGH" in visible


def test_truncate_before_encoding():
    text = "雪" * 139 + "&" + "extra"
    report = generate_html_report("a", {}, alerts=[{"description": text}])
    assert "雪" * 139 + "&amp;</td>" in report


def test_missing_optional_fields():
    report = generate_html_report(
        "b", {"bbox": None, "status": None}, alerts=[{"description": None}]
    )
    assert "No model data available" in report


def test_summary_counts_the_same_high_alerts_as_the_badges():
    alerts = [{"severity": level} for level in ("Critical", "HIGH", "medium", None)]
    report = generate_html_report("sample", {}, alerts=alerts)
    assert "Total alerts: 4 | High severity: 2" in report
    table = report.split("Total alerts:", 1)[1].split("</table>", 1)[0]
    assert table.count(">HIGH</span>") == 2


def test_report_table_fields_and_short_identifiers():
    job = "Station & 12<west> zone"
    report = generate_html_report(
        job, {"status": "a & b <phase>", "time_end": "Late <PM>"},
        alerts=[{"frame_index": "A&B", "type": "wind_&_rain_<east>"}],
        consistency_issues=[{"frame": "C<D", "mad_score": "E>F"}],
    )
    for value in (job, job[:12], job[:16], "A & B <PHASE>", "Late <PM>", "A&B",
                  "Wind & rain <east>", "C<D", "E>F"):
        assert escape(value) in report
        assert value not in report
    assert f"<title>AetherGIS Technical Report — {escape(job[:12])}</title>" in report
