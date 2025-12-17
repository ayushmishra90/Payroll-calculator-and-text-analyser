from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class TextReader:
    keep_pattern: re.Pattern = re.compile(r"[^a-z0-9 ]+")

    def read_text(self, file_path: str | Path) -> str:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"Input file not found: {path}")

        raw = path.read_text(encoding="utf-8")
        return raw

    def normalize(self, text: str) -> str:
        lower = text.lower()
        # remove punctuation/symbols; keep only a-z, 0-9, spaces
        cleaned = self.keep_pattern.sub(" ", lower)
        # collapse whitespace
        cleaned = re.sub(r"\s+", " ", cleaned).strip()
        return cleaned

    def read_and_normalize(self, file_path: str | Path) -> str:
        return self.normalize(self.read_text(file_path))
