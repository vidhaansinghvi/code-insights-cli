# Code Insights CLI (MVP)

A simple terminal-based CLI that analyzes a codebase (folder or ZIP), computes
basic metrics, runs a simple impact score, and generates an AI-style summary.

## Setup

```bash
git clone <your-repo-url> code-insights-cli
cd code-insights-cli

python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

pip install -r requirements.txt
