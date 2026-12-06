import sys

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from load_corpus import documents, ds

if len(sys.argv) != 2 or not sys.argv[1].strip():
    print('Usage: python baseline_search.py "your query"')
    sys.exit(1)

query = sys.argv[1]

vectorizer = TfidfVectorizer()
document_vectors = vectorizer.fit_transform(documents)
query_vector = vectorizer.transform([query])

scores = cosine_similarity(query_vector, document_vectors)[0]
ranked_indices = scores.argsort()[::-1]

document_count = len(documents)
total_tokens = 0

for abstract in documents:
    total_tokens += len(abstract.split())

average_length = total_tokens / document_count

print(f"Loaded {document_count} documents")
print(f"{document_count} documents, {total_tokens} tokens, "
      f"{average_length:.0f} tokens/doc on average")
print()

print(f'Query: "{query}"')
print()

if scores[ranked_indices[0]] == 0:
    print("No matching terms found in the abstracts.")

for rank, index in enumerate(ranked_indices[:5], start=1):
    if scores[index] == 0:
        break

    paper = ds[index]
    abstract_preview = " ".join(documents[index].split())[:180]

    print(
        f"{rank}. (score {scores[index]:.3f}) "
        f"{paper['title']} - {abstract_preview}..."
    )
    print()
