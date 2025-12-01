# backend/fake_backend.py

import asyncio
from typing import AsyncGenerator

from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import StreamingResponse

app = FastAPI(title="Code Insights Fake Backend")


@app.post("/remediate")
async def remediate(
    llm: str = Form(...),
    dialect: str = Form(...),
    report_file: UploadFile = File(...),
    zip_file: UploadFile = File(...),
):
    """
    Fake remediation endpoint.

    Accepts:
      - llm: model name
      - dialect: SQL dialect
      - report_file: Excel report
      - zip_file: code archive

    Returns:
      - Streaming text/plain response that simulates LLM remediation output.
    """

    async def stream() -> AsyncGenerator[str, None]:
        # In a real backend you would read the files and run analysis here.
        # For now we just simulate steps.

        yield "[LLM Streaming Output] Step 1: Analyzing SQL queries...\n"
        yield "  - Detected 14 slow-running queries\n"
        yield "  - Identified missing index opportunities\n\n"
        await asyncio.sleep(0.7)

        yield "Step 2: Rewriting queries for Oracle dialect...\n"
        yield "  - Rewrote SELECT statements for better filtering\n"
        yield "  - Added partition pruning suggestions\n\n"
        await asyncio.sleep(0.7)

        yield "Step 3: Code-level improvements...\n"
        yield "  - Flagged deprecated methods\n"
        yield "  - Recommended pagination improvements\n\n"
        await asyncio.sleep(0.7)

        yield "Step 4: Final summary ready.\n"
        yield "  - Suggested next steps for remediation rollout.\n"

    return StreamingResponse(stream(), media_type="text/plain")
