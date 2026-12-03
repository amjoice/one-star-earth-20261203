"""make.fun entry: One-Star Earth — an alien tourist's verdict.

The review files one specific grievance (crossing a single street inside
a honking metal box) and lands its verdict last: walking back to orbit
was faster. Standard library only; the output never changes between runs.
"""

from pathlib import Path

_GRIEVANCE = (
    "One star for transport: to cross one street I sat in a metal box "
    "while other metal boxes honked at my metal box."
)
_VERDICT = "I walked back to orbit; it was faster."
OUTPUT_PATH = Path("/output/entry.txt")
_MIN_LEN = 1
_MAX_LEN = 200
_MAX_SENTENCES = 2


def _assemble_review() -> str:
    parts = [_GRIEVANCE, _VERDICT]
    review = " ".join(part.strip() for part in parts if part.strip())
    return review


def _count_sentences(text: str) -> int:
    endings = [".", "!", "?"]
    total = 0
    for mark in endings:
        total += text.count(mark)
    return total


def _validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is only white space")
    if len(text) < _MIN_LEN or len(text) > _MAX_LEN:
        raise ValueError(f"entry length {len(text)} outside gate {_MIN_LEN}-{_MAX_LEN}")
    if _count_sentences(text) > _MAX_SENTENCES:
        raise ValueError("entry has more than two sentences")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def _write_entry(text: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


def main() -> None:
    review = _assemble_review()
    _validate(review)
    _write_entry(review, OUTPUT_PATH)


if __name__ == "__main__":
    main()
