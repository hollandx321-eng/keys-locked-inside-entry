"""Keys locked themselves inside: one-sentence excuse, rebuild B."""
import os

ENTRY = "We barricaded ourselves inside at 7:47, chained the door at 7:48, and mailed your spare to Rudi only after he admitted leaving us in yesterday's rain: revenge."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
