import os
import warnings
from dotenv import load_dotenv
from langchain_postgres import PGVector
from langchain_openai import OpenAIEmbeddings

load_dotenv()
warnings.filterwarnings("ignore")

def search_vector_by_question(question: str) : 
    
    embedding = OpenAIEmbeddings(model="text-embedding-3-small")
    
    connection_string = (
        f"postgresql+psycopg://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}"
        f"@{os.getenv('POSTGRES_HOST')}:{os.getenv('POSTGRES_PORT')}/{os.getenv('POSTGRES_DB')}"
    )

    vector_search = PGVector.from_existing_index(
        embedding=embedding,
        connection=connection_string,
        collection_name="pdf_embeddings"
    )

    results = vector_search.similarity_search_with_score(question, k=10)
    chunks = []
    for i, (doc, score) in enumerate(results, start=1):
        chunks.append(doc.page_content)
    return chunks


