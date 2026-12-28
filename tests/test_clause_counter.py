from reader.clause_counter import count_clauses


def test_count_six_clauses():
    text = """
    1. Purpose
    2. Confidential Information
    3. Obligations
    4. Exclusions
    5. Duration
    6. Governing Law
    """

    assert count_clauses(text) == 6


def test_count_two_clauses():
    text = """
    1. Purpose
    2. Duration
    """

    assert count_clauses(text) == 2


def test_empty_text():
    assert count_clauses("") == 0


def test_text_without_clauses():
    text = """
    This is an agreement.
    The parties agree to the terms.
    """

    assert count_clauses(text) == 0
