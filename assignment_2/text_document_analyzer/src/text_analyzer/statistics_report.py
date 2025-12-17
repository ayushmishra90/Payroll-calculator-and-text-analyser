from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple


@dataclass(frozen=True)
class StatisticsReport:
    """summary 
    """
    freq_map: Dict[str, int]

    def total_word_count(self) -> int:
        return sum(self.freq_map.values())

    def unique_word_count(self) -> int:
        return len(self.freq_map)

    def average_word_length(self) -> float:
        total = self.total_word_count()
        if total == 0:
            return 0.0
        total_len = sum(len(word) * count for word, count in self.freq_map.items())
        return total_len / total

    def longest_word(self) -> str:
        if not self.freq_map:
            return ""
        # longest length, then alphabetical for stability
        return sorted(self.freq_map.keys(), key=lambda w: (-len(w), w))[0]

    def most_frequent_word(self) -> Tuple[str, int]:
        if not self.freq_map:
            return ("", 0)
        # highest count, then alphabetical for stability
        word = sorted(self.freq_map.items(), key=lambda x: (-x[1], x[0]))[0]
        return word

    def format_report(self, top_words: List[Tuple[str, int]] | None = None) -> str:
        top_words = top_words or []
        mf_word, mf_count = self.most_frequent_word()

        lines = []
        lines.append("Text Document Analyzer Report")
        lines.append("=" * 30)
        lines.append(f"Total words (after filtering): {self.total_word_count()}")
        lines.append(f"Unique words: {self.unique_word_count()}")
        lines.append(f"Average word length: {self.average_word_length():.2f}")
        lines.append(f"Longest word: {self.longest_word()}")
        lines.append(f"Most frequent word: {mf_word} ({mf_count})")
        lines.append("")
        lines.append("Top Words")
        lines.append("-" * 30)

        if not top_words:
            lines.append("(no words)")
        else:
            for w, c in top_words:
                lines.append(f"{w}: {c}")

        lines.append("")
        return "\n".join(lines)

    def exportReport(self, outputFilePath: str | Path, report_text: str) -> None:
        path = Path(outputFilePath)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(report_text, encoding="utf-8")
