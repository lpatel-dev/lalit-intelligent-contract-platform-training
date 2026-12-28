import re


def count_clauses(text: str) -> int:
    """
    Count numbered clauses in contract text.
    """

    pattern = r"^\s*\d+\.\s+"

    clauses = re.findall(pattern, text, re.MULTILINE)

    return len(clauses)
