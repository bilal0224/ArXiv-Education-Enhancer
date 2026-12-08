import os

# Credentials are read from environment variables (see .env.example).
# Never commit real keys to this file.
CLUSTER_URL = os.getenv("WEAVIATE_CLUSTER_URL", "")
WEAVIATE_AUTH_KEY = os.getenv("WEAVIATE_AUTH_KEY", "")
HUGGINGFACEHUB_API_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN", "")
OPEN_AI_KEY = os.getenv("OPENAI_API_KEY", "")

PICK_PAPERS_TO_SCRAP = 2
# to avoid API overuse errors:
PICK_PAPERS_TO_SUMMARIZE = 1
QUERIES_TO_PERFORM = 3
TOP_K_SEARCH = 3
PAPER_TO_REF = 3
