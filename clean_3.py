import json
import re


def extract_time_complexity(solution_text):

    pattern = r"O\([^)]+\)"
    matches = re.findall(pattern, solution_text)

    if matches:
        return matches[-1]   # choose the last occurrence
    else:
        return "Unknown"


def process_dataset(input_file, output_file):

    with open(input_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    for item in data:
        solution = item.get("solution", "")
        item["time_complexity"] = extract_time_complexity(solution)

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print("Time complexity extracted successfully!")


process_dataset(
    "final_cleaned_dataset_2.json",
    "dataset_with_complexity_3.json"
)