import json


def build_document(problem):
    """
    Convert a structured problem entry into a RAG document
    """

    topics = ", ".join(problem.get("topics", []))
    constraints = "\n".join(problem.get("constraints", []))
    hints = " ".join(problem.get("hints", []))

    document = f"""
Problem Title: {problem.get("title", "")}

Difficulty: {problem.get("difficulty", "")}

Description:
{problem.get("description", "")}

Topics:
{topics}

Constraints:
{constraints}

Hints:
{hints}

Expected Time Complexity:
{problem.get("time_complexity", "Unknown")}
"""

    return document.strip()


def build_rag_documents(input_file, output_file):

    with open(input_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    documents = []

    for problem in data:

        doc = build_document(problem)

        documents.append({
            "id": str(problem.get("problem_id")),
            "document": doc
        })

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(documents, f, indent=4)

    print(f"RAG documents saved to {output_file}")
    print(f"Total documents created: {len(documents)}")


if __name__ == "__main__":

    build_rag_documents(
        "dataset_with_complexity_3.json",
        "rag_documents.json"
    )