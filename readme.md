# ArXiv Education Enhancer

A retrieval-augmented generation (RAG) assistant that enriches educational content with findings from relevant arXiv papers and lists the papers it used as references.

The user enters a piece of text (for example, a statement from lecture notes). The system finds related research on arXiv, summarizes it, and returns an enhanced version of the text along with the source papers.

Team course project for Generative AI at LUMS (2024). See the project poster: [G10-Poster.pdf](G10-Poster.pdf).

## How it works

```
User text
   │
   ▼
1. Multi-query generation    Mistral-7B-Instruct rewrites the input into several search queries
   │
   ▼
2. Vector search + fusion    Each query searches a Weaviate index of arXiv titles and abstracts
   │                         (Hugging Face sentence embeddings); results are merged with
   │                         Reciprocal Rank Fusion
   ▼
3. Paper retrieval           Top-ranked papers are loaded from arXiv; the PDF text is extracted
   │                         and the reference section is removed
   ▼
4. Summarization             GPT-3.5 summarizes each paper
   │
   ▼
5. Generation                GPT-3.5 enhances the original text using the summaries
   │
   ▼
Enhanced text + list of reference papers (title, authors, link, summary)
```

| File | Role |
| --- | --- |
| `chatbot.py` | Streamlit chat interface and pipeline orchestration |
| `paper_extractor.py` | Multi-query generation, vector search, Reciprocal Rank Fusion, arXiv loading |
| `scrapper.py` | Downloads paper PDFs, extracts text, strips references |
| `summarizer.py` | Summarizes each paper |
| `generator.py` | Produces the enhanced content |
| `wv_client.py` | One-time script that embeds arXiv metadata and loads it into Weaviate |
| `config.py` | Settings (papers to retrieve, queries, top-k); reads API keys from environment variables |

## Running it

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Set your API keys as environment variables (see `.env.example`):
   `OPENAI_API_KEY`, `HUGGINGFACEHUB_API_TOKEN`, `WEAVIATE_CLUSTER_URL`, `WEAVIATE_AUTH_KEY`
3. Build the vector index once by running `wv_client.py` on an arXiv metadata snapshot (JSON lines with id, title, authors and abstract; the script reads `split/split_papers_6.json`).
4. Start the app:
   ```
   streamlit run chatbot.py
   ```

## Tech stack

Python, Streamlit, LangChain, Weaviate, Hugging Face (sentence-transformers embeddings, Mistral-7B-Instruct), OpenAI GPT-3.5, PyPDF2.
