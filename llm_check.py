import ollama

question = (
    "In the abstracts of arXiv:1409.8581 and arXiv:1506.01171, what is the "
    "target language of each translation system? Which study uses "
    "source-side preprocessing, and what five component models does the "
    "other study combine?"
)

response = ollama.chat(
    model="qwen2.5:0.5b",
    messages=[{"role": "user", "content": question}],
)

print(response["message"]["content"])
