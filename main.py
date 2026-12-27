import os

TEXT = "3pm. 0 drops since noon. refill me or i tell the spoon what you did."


def validate(text: str) -> None:
    """Guard the brief's essentials: a 3pm text from the cup asking for a refill."""
    assert "3pm" in text, "entry must be timestamped 3pm"
    assert "refill" in text, "entry must ask for a refill"
    assert 0 < len(text) <= 140, "entry must fit a single short text message"
    # Keep the README honest about the premise, when it ships alongside main.py.
    readme = os.path.join(os.path.dirname(os.path.abspath(__file__)), "README.md")
    if os.path.exists(readme):
        with open(readme, encoding="utf-8") as f:
            doc = f.read().lower()
        assert "3 pm" in doc and "refill" in doc, "README must match the 3pm refill premise"


def main() -> None:
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
