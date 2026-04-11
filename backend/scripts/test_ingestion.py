from app.ingestion.loader import load_pdf
from app.ingestion.chunker import chunk_documents
file_path = "data/raw_docs/sample.pdf"

docs = load_pdf(file_path)
chunks = chunk_documents(docs)
print("Total pages:",len(docs))
print("Total chunks:",len(chunks))
print("Sample chunk:",chunks[0].page_content[:300])