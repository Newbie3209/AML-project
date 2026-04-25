import json

input_file = "merged_problems.json"
output_file = "leetcode_clean.json"

with open(input_file, encoding="utf-8") as f:
    data = json.load(f)

problems = data["questions"]   # IMPORTANT

cleaned = []

for problem in problems:

    cleaned_problem = {
        "problem_id": problem.get("problem_id"),
        "title": problem.get("title"),
        "difficulty": problem.get("difficulty"),
        "topics": problem.get("topics"),
        "description": problem.get("description"),
        "constraints": problem.get("constraints"),
        "hints": problem.get("hints"),
        "solution": problem.get("solution")
    }

    cleaned.append(cleaned_problem)

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(cleaned, f, indent=2, ensure_ascii=False)

print("Dataset cleaned successfully!")