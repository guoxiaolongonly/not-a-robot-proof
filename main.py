import os

def proof_line():
    """Two habits no robot would bother faking, in one sentence."""
    parts = [
        "I rehearse phone calls before making them",
        "and keep a drawer of chargers",
        "for phones I threw away years ago.",
    ]
    return " ".join(parts)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(proof_line())


if __name__ == "__main__":
    main()
