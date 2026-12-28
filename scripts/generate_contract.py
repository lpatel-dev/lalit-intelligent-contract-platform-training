from pathlib import Path


def generate_contract(
    template: str,
    party_a: str,
    party_b: str
) -> str:
    """
    Replace party placeholders in an NDA template.
    """

    if not party_a.strip():
        raise ValueError("Party A name cannot be empty")

    if not party_b.strip():
        raise ValueError("Party B name cannot be empty")

    contract = template.replace("{{PARTY_A}}", party_a)
    contract = contract.replace("{{PARTY_B}}", party_b)

    return contract


def main() -> None:
    template_path = Path("data/templates/nda_template.txt")
    output_path = Path("data/generated/sample_nda_generated.txt")

    template = template_path.read_text(encoding="utf-8")

    contract = generate_contract(
        template=template,
        party_a="ABC Technologies",
        party_b="XYZ Solutions"
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(contract, encoding="utf-8")

    print(f"Contract generated successfully: {output_path}")


if __name__ == "__main__":
    main()