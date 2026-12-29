
from datetime import datetime
import json
from pathlib import Path


def create_report():
    """Create a simple project activity report."""

    report = {
        "project": "Personal Data Toolkit",
        "version": "1.0.0",
        "created_at": datetime.now().isoformat(),
        "status": "active",
        "tools": [
            "data processing",
            "automation",
            "report generation"
        ]
    }

    output = Path("report.json")
    output.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    print(f"Report successfully created: {output}")


if __name__ == "__main__":
    create_report()
