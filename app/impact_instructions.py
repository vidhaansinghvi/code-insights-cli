# app/impact_instructions.py

from typing import Dict, Any


class ImpactAnalyzer:
    def assess_impact(self, metrics: Dict[str, Any]) -> Dict[str, Any]:
        total_files = metrics.get("total_files", 0)
        total_lines = metrics.get("total_lines", 0)

        if total_lines > 200_000 or total_files > 2_000:
            risk = "high"
        elif total_lines > 50_000 or total_files > 500:
            risk = "medium"
        else:
            risk = "low"

        return {
            "risk_level": risk,
            "reason": f"{total_files} files, {total_lines} lines of code",
        }
