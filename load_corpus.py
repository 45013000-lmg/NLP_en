import json

ds = []
documents = []

with open("data/arxiv_cs_cl_2000.jsonl", encoding="utf-8") as file:
    for line in file:
        paper = json.loads(line)
        ds.append(paper)
        documents.append(paper["abstract"].strip())

if __name__ == "__main__":
    document_count = len(documents)
    total_tokens = 0

    for abstract in documents:
        total_tokens += len(abstract.split())


    if document_count > 0:
        average_length = total_tokens / document_count

    average_length = total_tokens / document_count if document_count else 0

    print(f"Loaded {document_count} documents")
    print(f"{document_count} documents, {total_tokens} tokens, "
          f"{average_length:.0f} tokens/doc on average")
