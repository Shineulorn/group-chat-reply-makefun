"""Group-chat argument reply entry for make.fun."""
import os

# One reply; argument over.
ENTRY = "I have just added Grandma to this chat. Please, continue."
MAX_CHARS = 200


def main():
    assert 0 < len(ENTRY) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
