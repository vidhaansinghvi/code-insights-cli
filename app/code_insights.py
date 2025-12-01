# app/code_insights.py

from pathlib import Path
from typing import Dict, Any, List


class CodeAnalyzer:
    def analyze_codebase(self, root_path: str) -> Dict[str, Any]:
        root = Path(root_path).resolve()
        files = self._collect_files(root)

        total_lines = 0
        file_stats: List[Dict[str, Any]] = []

        for f in files:
            try:
                line_count = sum(1 for _ in f.open("r", encoding="utf-8", errors="ignore"))
            except Exception:
                line_count = 0

            total_lines += line_count
            file_stats.append(
                {
                    "path": str(f.relative_to(root)),
                    "lines": line_count,
                    "extension": f.suffix,
                }
            )

        metrics = {
            "root": str(root),
            "total_files": len(files),
            "total_lines": total_lines,
            "file_stats": file_stats,
            "language_hint": self._guess_language(file_stats),
        }

        metrics["quality_score"] = self._calculate_quality_score(metrics)
        metrics["dependencies"] = self._analyze_dependencies(root)

        return metrics

    def _collect_files(self, root: Path) -> List[Path]:
        return [p for p in root.rglob("*") if p.is_file()]

    def _guess_language(self, file_stats: List[Dict[str, Any]]) -> str:
        ext_counts = {}
        for s in file_stats:
            ext = s["extension"]
            if not ext:
                continue
            ext_counts[ext] = ext_counts.get(ext, 0) + 1

        if not ext_counts:
            return "unknown"

        most_common_ext = max(ext_counts, key=ext_counts.get)
        if most_common_ext == ".py":
            return "python"
        if most_common_ext == ".cs":
            return "csharp"
        if most_common_ext in [".js", ".ts"]:
            return "javascript/typescript"
        return most_common_ext.lstrip(".")

    def _calculate_quality_score(self, metrics: Dict[str, Any]) -> float:
        # Very simple “fake” score for MVP
        total_files = metrics["total_files"]
        total_lines = metrics["total_lines"]

        if total_files == 0 or total_lines == 0:
            return 50.0

        avg_lines = total_lines / max(total_files, 1)
        score = 80.0

        if avg_lines > 500:
            score -= 15
        elif avg_lines > 200:
            score -= 5

        if total_files > 500:
            score -= 10
        elif total_files > 200:
            score -= 5

        return max(0.0, min(100.0, score))

    def _analyze_dependencies(self, root: Path) -> Dict[str, Any]:
        # Placeholder for dependency analysis
        requirements = (root / "requirements.txt")
        deps = []
        if requirements.exists():
            for line in requirements.read_text(encoding="utf-8", errors="ignore").splitlines():
                line = line.strip()
                if line and not line.startswith("#"):
                    deps.append(line)

        return {"requirements": deps}
