# cli/main.py

import argparse
from datetime import datetime
from pathlib import Path
import sys

import requests


DEFAULT_BACKEND_URL = "http://127.0.0.1:5001/remediate"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="code-insights",
        description="Code Insights CLI - send report + code to backend for LLM remediation.",
    )

    parser.add_argument(
        "--report",
        required=True,
        help="Path to the Code Insights report file (e.g. report.xlsx).",
    )
    parser.add_argument(
        "--src",
        required=True,
        help="Path to the source ZIP file (e.g. src.zip).",
    )
    parser.add_argument(
        "--llm",
        default="gpt-4o",
        help="LLM model name to send to backend (default: gpt-4o).",
    )
    parser.add_argument(
        "--dialect",
        default="oracle",
        help="SQL dialect (e.g. oracle, postgres, sqlserver).",
    )
    parser.add_argument(
        "--backend-url",
        default=DEFAULT_BACKEND_URL,
        help=f"Backend remediation endpoint (default: {DEFAULT_BACKEND_URL}).",
    )

    return parser.parse_args()


def validate_files(report_path: Path, src_path: Path) -> bool:
    ok = True

    print("[Code Insights] Validating files...")
    if report_path.is_file():
        print(f"   ✔ report file found: {report_path}")
    else:
        print(f"   ✘ report file NOT found: {report_path}")
        ok = False

    if src_path.is_file():
        print(f"   ✔ src zip found: {src_path}")
    else:
        print(f"   ✘ src zip NOT found: {src_path}")
        ok = False

    if not ok:
        print("[Code Insights] Validation failed. Aborting.")
    return ok


def main() -> None:
    args = parse_args()

    report_path = Path(args.report).expanduser().resolve()
    src_path = Path(args.src).expanduser().resolve()

    print("[Code Insights] Starting remediation job...")

    if not validate_files(report_path, src_path):
        sys.exit(1)

    # Prepare remediation output path
    out_dir = Path.cwd() / "codeinsights_remediation"
    out_dir.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    out_path = out_dir / f"ci_output_{timestamp}.txt"

    print("\n[Code Insights] Uploading files to backend...")

    try:
        with report_path.open("rb") as report_f, src_path.open("rb") as src_f:
            files = {
                "report_file": ("report.xlsx", report_f, "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"),
                "zip_file": ("src.zip", src_f, "application/zip"),
            }
            data = {
                "llm": args.llm,
                "dialect": args.dialect,
            }

            response = requests.post(
                args.backend_url,
                data=data,
                files=files,
                stream=True,
                timeout=60,
            )
    except Exception as e:
        print(f"[Code Insights] Error connecting to backend: {e}")
        sys.exit(1)

    if not response.ok:
        print(f"[Code Insights] Backend returned error: {response.status_code}")
        sys.exit(1)

    print("[Code Insights] Files uploaded successfully.\n")
    print("[Code Insights] Request accepted. Streaming LLM remediation output...")
    print("------------------------------------------------------------")

    streamed_lines = []

    try:
        for line in response.iter_lines(decode_unicode=True):
            if not line:
                print()
                streamed_lines.append("")
                continue

            print(line)
            streamed_lines.append(line)
    finally:
        print("------------------------------------------------------------")

    # Simulate local remediation report generation + download
    print("\n[Code Insights] Generating remediation report...")
    print("[Code Insights] Downloading corrected file...")

    # Write streamed content into a local remediation file
    with out_path.open("w", encoding="utf-8") as f:
        f.write("[Code Insights Remediation Output]\n\n")
        f.write(f"LLM Model : {args.llm}\n")
        f.write(f"Dialect   : {args.dialect}\n")
        f.write(f"Report    : {report_path}\n")
        f.write(f"Source    : {src_path}\n")
        f.write("\n--- LLM Streaming Output ---\n")
        for l in streamed_lines:
            f.write(l + "\n")

    print(f"   ✔ Remediation complete")
    print(f"   ✔ Output saved to: {out_path}")
    print("\nDone.")


if __name__ == "__main__":
    main()
