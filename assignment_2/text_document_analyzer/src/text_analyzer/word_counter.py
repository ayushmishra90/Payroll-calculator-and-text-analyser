from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Tuple


DEFAULT_STOP_WORDS = {
    # at least 20 stop words (given list)
    "the", "and", "is", "at", "which", "on", "a", "an", "as", "are",
    "was", "were", "been", "be", "have", "has", "had", "do", "does", "did",
}


@dataclass
class WordCounter:
    """
    Tokenizes normalized text (lowercase + punctuation removed),
    filters short words (<3 chars), removes stop words, and counts frequencies.
    """
    stop_words: set[str] = field(default_factory=lambda: set(DEFAULT_STOP_WORDS))

    def tokenize(self, normalized_text: str) -> List[str]:
        # text is expected to contain only alphanumerics and spaces
        if not normalized_text:
            return []
        return normalized_text.split()

    def count_frequencies(self, words: Iterable[str]) -> Dict[str, int]:
        freq: Dict[str, int] = {}
        for w in words:
            if len(w) < 3:
                continue
            if w in self.stop_words:
                continue
            freq[w] = freq.get(w, 0) + 1
        return freq

    def analyze(self, normalized_text: str) -> Dict[str, int]:
        tokens = self.tokenize(normalized_text)
        return self.count_frequencies(tokens)

    def getTopNWords(self, freq_map: Dict[str, int], n: int) -> List[Tuple[str, int]]:
        """
        Returns top N words sorted by frequency descending, then alphabetically.
        """
        if n <= 0:
            return []
        items = list(freq_map.items())
        items.sort(key=lambda x: (-x[1], x[0]))
        return items[:n]

    def getWordsStartingWith(self, freq_map: Dict[str, int], prefix: str) -> List[str]:
        """
        Returns words that start with prefix (case-insensitive),
        sorted alphabetically.
        """
        if prefix is None:
            return []
        p = prefix.lower()
        matches = [w for w in freq_map.keys() if w.startswith(p)]
        matches.sort()
        return matches
