# app/process_report.py

from typing import Dict, Any


class ReportGenerator:
    def generate_report(self, metrics: Dict[str, Any], impact: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "summary": {
                "root": metrics.get("root"),
                "language": metrics.get("language_hint", "unknown"),
                "total_files": metrics.get("total_files", 0),
                "total_lines": metrics.get("total_lines", 0),
                "quality_score": metrics.get("quality_score", 0.0),
            },
            "impact": impact,
            "metrics": metrics,
        }
