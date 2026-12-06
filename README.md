# The Research Paper Navigator

Search natural language processing papers by their English abstracts.

## Corpus

- Source: [Cornell University arXiv Dataset](https://www.kaggle.com/datasets/Cornell-University/arxiv)
- Size: 2,000 English abstracts from Computation and Language (cs.CL).
- I chose this corpus because abstracts are short, searchable descriptions of research papers, and the metadata lets search results link back to the original papers.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

In a Kaggle notebook, read the source snapshot line by line and keep the first 2,000 papers tagged `cs.CL` with non-empty abstracts. Export the `id`, `title`, `authors`, `categories`, and `abstract` fields as one JSON record per line, then place the file at `data/arxiv_cs_cl_2000.jsonl`.

With [Ollama](https://ollama.com/download) installed, run these commands from the project directory:

```bash
python load_corpus.py
python baseline_search.py "statistical machine translation"
ollama pull qwen2.5:0.5b
python llm_check.py
```

## Week 1 Progress

I set up a Python virtual environment and a GitHub repository for my Research Paper Navigator.
I selected 2,000 arXiv abstracts tagged `cs.CL` because they provide concise descriptions of NLP papers that can be searched by topic.
I wrote a corpus loader and a TF-IDF search script, then recorded examples of good and poor search results.
The original arXiv metadata file was 5.78 GB, so I filtered it in a Kaggle notebook and downloaded only the subset I needed.
I also called Qwen2.5 0.5B from Python through Ollama and saved its answer to a corpus-specific question.
