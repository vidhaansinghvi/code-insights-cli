# app/csharp_impact_instructions.py

from typing import Dict, Any

from .impact_instructions import ImpactAnalyzer


class CSharpImpactAnalyzer(ImpactAnalyzer):
    def assess_impact(self, metrics: Dict[str, Any]) -> Dict[str, Any]:
        base = super().assess_impact(metrics)
        csharp_info = metrics.get("csharp", {})
        cs_files = csharp_info.get("cs_files", 0)

        if cs_files > 1_000:
            base["risk_level"] = "high"
            base["reason"] += f"; large C# surface ({cs_files} .cs files)"

        return base
