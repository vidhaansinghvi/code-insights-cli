# app/ai_summarizer.py

from typing import Dict, Any


class AISummarizer:
    def summarize(self, report: Dict[str, Any]) -> str:
        summary = report.get("summary", {})
        impact = report.get("impact", {})

        lang = summary.get("language", "unknown")
        total_files = summary.get("total_files", 0)
        total_lines = summary.get("total_lines", 0)
        quality = summary.get("quality_score", 0.0)
        risk = impact.get("risk_level", "unknown")

        lines_per_file = 0
        if total_files:
            lines_per_file = total_lines / total_files

        parts = [
            f"This codebase looks like **{lang}** with {total_files} files and {total_lines} total lines.",
            f"Average size is about {lines_per_file:.1f} lines per file.",
            f"Quality score is {quality:.1f}/100 with overall risk rated as **{risk}**.",
        ]

        if risk == "high":
            parts.append("Focus on breaking the work into smaller slices and adding tests for high-impact areas.")
        elif risk == "medium":
            parts.append("You can ship, but you should prioritize tests and cleanup in the busy modules.")
        else:
            parts.append("Risk looks manageable. Keep an eye on growth and complexity over time.")

        return " ".join(parts)
