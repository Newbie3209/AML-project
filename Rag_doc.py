import json


def build_document(problem):

    topics = ", ".join(problem["topics"])
    constraints = " ".join(problem["constraints"])
    hints = " ".join(problem["hints"])

    document = f"""
    Problem Title: {problem['title']}

    Difficulty: {problem['difficulty']}

    Description:
    {problem['description']}

    Topics:
    {topics}

    Constraints:
    {constraints}

    Hints:
    {hints}

    Expected Time Complexity:
    {problem['time_complexity']}
    """

    return document.strip()


with open("dataset_with_complexity_3.json","r",encoding="utf-8") as f:
    data = json.load(f)

documents = []

for problem in data:

    doc = build_document(problem)

    documents.append({
        "id": problem["problem_id"],
        "document": doc
    })


with open("rag_documents.json","w",encoding="utf-8") as f:
    json.dump(documents,f,indent=4)

print("RAG documents created.")