# app/csharp_code_insights.py

from pathlib import Path
from typing import Dict, Any

from .code_insights import CodeAnalyzer


class CSharpAnalyzer(CodeAnalyzer):
    def analyze_csharp_specific(self, root_path: str) -> Dict[str, Any]:
        base_metrics = self.analyze_codebase(root_path)
        root = Path(root_path).resolve()

        csproj_files = list(root.rglob("*.csproj"))
        solution_files = list(root.rglob("*.sln"))
        cs_files = [p for p in root.rglob("*.cs")]

        csharp_data = {
            "cs_files": len(cs_files),
            "csproj_files": [str(p.relative_to(root)) for p in csproj_files],
            "solution_files": [str(p.relative_to(root)) for p in solution_files],
        }

        base_metrics["csharp"] = csharp_data
        base_metrics["language_hint"] = "csharp"
        return base_metrics
