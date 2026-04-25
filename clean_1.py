import json
import re


def clean_text(text):
    if not text:
        return ""

    # remove HTML tags
    text = re.sub(r"<.*?>", "", text)

    # remove markdown headings and separators
    text = re.sub(r"\[TOC\]", "", text)
    text = re.sub(r"#+", "", text)
    text = re.sub(r"---+", "", text)

    # remove latex formatting $$O(n)$$ -> O(n)
    text = re.sub(r"\$\$(.*?)\$\$", r"\1", text)

    # remove extra whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def clean_dataset(input_file, output_file):

    with open(input_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    cleaned_data = []

    for item in data:

        cleaned_entry = {
            "problem_id": item.get("problem_id"),
            "title": clean_text(item.get("title", "")),
            "difficulty": item.get("difficulty"),
            "topics": item.get("topics", []),
            "description": clean_text(item.get("description", "")),
            "constraints": [clean_text(c) for c in item.get("constraints", [])],
            "hints": [clean_text(h) for h in item.get("hints", [])],
            "solution": clean_text(item.get("solution", ""))
        }

        cleaned_data.append(cleaned_entry)

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(cleaned_data, f, indent=4)

    print("Cleaning complete!")


clean_dataset(
    "leetcode_clean.json",
    "cleaned_leetcode_dataset_1.json"
)