"""Load the dataset from this folder, show one resume and check its labels.

    python examples/quickstart.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(split):
    with open(ROOT / "data" / f"{split}.jsonl", encoding="utf-8") as file:
        return [json.loads(line) for line in file]


splits = {name: load(name) for name in ["train", "validation", "test"]}
for name, rows in splits.items():
    print(f"{name:<11}{len(rows):>4} resumes")

row = splits["train"][0]
print(f"\n{row['id']}  ->  pdf/{row['id']}.pdf")
for entity in row["entities"][:8]:
    print(f"  {entity['label']:<10}{entity['text']}")

# every label points at the exact characters of the text
for rows in splits.values():
    for row in rows:
        for entity in row["entities"]:
            words = row["text"][entity["start"]:entity["end"]]
            assert " ".join(words.split()) == entity["text"], (row["id"], entity)
print("\nAll labels match the text.")
