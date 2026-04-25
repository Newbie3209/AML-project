import json
import re


def clean_text(text):
    if not text:
        return ""

    # remove markdown symbols
    text = re.sub(r"\*\*", "", text)

    # remove repeated spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def clean_description(desc):
    if not desc:
        return ""

    # remove example sections
    desc = re.split(r"Example\s*\d+:", desc)[0]

    # remove "Constraints:" if present
    desc = desc.replace("Constraints:", "")

    desc = re.sub(r"\s+", " ", desc)

    return desc.strip()


def clean_dataset(input_file, output_file):

    with open(input_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    cleaned_data = []

    for item in data:

        entry = {
            "problem_id": item["problem_id"],
            "title": clean_text(item["title"]),
            "difficulty": item["difficulty"],
            "topics": item["topics"],
            "description": clean_description(item["description"]),
            "constraints": item["constraints"],
            "hints": [clean_text(h) for h in item["hints"]],
            "solution": clean_text(item["solution"])
        }

        cleaned_data.append(entry)

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(cleaned_data, f, indent=4)

    print("Dataset cleaned successfully.")


clean_dataset(
    "cleaned_leetcode_dataset_1.json",
    "final_cleaned_dataset_2.json"
)