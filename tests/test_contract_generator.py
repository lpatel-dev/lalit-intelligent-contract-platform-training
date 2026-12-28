import pytest

from scripts.generate_contract import generate_contract


def test_generate_contract_replaces_party_names():
    template = """
    Agreement between {{PARTY_A}} and {{PARTY_B}}.
    """

    result = generate_contract(
        template=template,
        party_a="ABC Technologies",
        party_b="XYZ Solutions"
    )

    assert "ABC Technologies" in result
    assert "XYZ Solutions" in result
    assert "{{PARTY_A}}" not in result
    assert "{{PARTY_B}}" not in result


def test_generate_contract_rejects_empty_party_a():
    template = "Agreement between {{PARTY_A}} and {{PARTY_B}}."

    with pytest.raises(ValueError):
        generate_contract(
            template=template,
            party_a="",
            party_b="XYZ Solutions"
        )


def test_generate_contract_rejects_empty_party_b():
    template = "Agreement between {{PARTY_A}} and {{PARTY_B}}."

    with pytest.raises(ValueError):
        generate_contract(
            template=template,
            party_a="ABC Technologies",
            party_b="   "
        )