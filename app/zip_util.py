# app/zip_util.py

import shutil
import tempfile
import zipfile
from pathlib import Path
from typing import Optional


class ZipHandler:
    def __init__(self) -> None:
        self._temp_dir: Optional[Path] = None

    def extract_archive(self, zip_path: str) -> str:
        zip_path_obj = Path(zip_path).resolve()
        if not zip_path_obj.is_file():
            raise FileNotFoundError(f"{zip_path} does not exist")

        temp_dir = Path(tempfile.mkdtemp(prefix="code_insights_"))
        self._temp_dir = temp_dir

        with zipfile.ZipFile(zip_path_obj, "r") as zf:
            zf.extractall(temp_dir)

        return str(temp_dir)

    def cleanup_temp_files(self) -> None:
        if self._temp_dir and self._temp_dir.exists():
            shutil.rmtree(self._temp_dir, ignore_errors=True)
            self._temp_dir = None
