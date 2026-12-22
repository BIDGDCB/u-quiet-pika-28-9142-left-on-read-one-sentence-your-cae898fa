"""Entry program: writes the entry text to /output/entry.txt."""
import os

ENTRY = "I left you on read because I opened your message in the shower, drafted a reply with wet thumbs that just said 'hhhjj', and needed three business days to recover from the embarrassment."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
