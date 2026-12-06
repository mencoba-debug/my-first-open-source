"""Menampilkan daftar kontribusi open source dari contributions.json."""
import json
from pathlib import Path


def load(path="contributions.json"):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main():
    items = load(Path(__file__).with_name("contributions.json"))
    print("Kontribusi open source saya")
    for i, item in enumerate(items, start=1):
        print(f"{i}. [{item['type']}] {item['title']}")


if __name__ == "__main__":
    main()
