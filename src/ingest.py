import warnings
warnings.filterwarnings("ignore")

import os
import psutil
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_postgres import PGVector

load_dotenv()

def print_resource_usage(step: str):
    """Mostra uso de CPU, memória e disco no console."""
    cpu_percent = psutil.cpu_percent(interval=0.1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    print(f"\n{'='*50}")
    print(f"📊 Resource Usage - {step}")
    print(f"{'='*50}")
    print(f"🖥️  CPU:    {cpu_percent:>6.1f}%")
    print(f"🧠 Memory: {memory.percent:>6.1f}% ({memory.used / (1024**3):.2f} GB / {memory.total / (1024**3):.2f} GB)")
    print(f"💾 Disk:   {disk.percent:>6.1f}% ({disk.used / (1024**3):.2f} GB / {disk.total / (1024**3):.2f} GB)")
    print(f"{'='*50}\n")

def load_and_process_pdf():
    print_resource_usage("Initial")

    # Carregar PDF
    print("📄 Loading PDF...")
    loader = PyPDFLoader("sample-reits-guide.pdf")
    print_resource_usage("After PDF Load")

    # Dividir em chunks
    print("✂️  Splitting documents...")
    textSplitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    documents = textSplitter.split_documents(loader.load())
    print(f"   → {len(documents)} chunks created")
    print_resource_usage("After Text Splitting")

    # Criar embeddings
    print("🔢 Creating embeddings model...")
    embedding = OpenAIEmbeddings(model="text-embedding-3-small")
    print_resource_usage("After Embeddings Model Init")

    # Connection string do PostgreSQL via variáveis de ambiente
    connection_string = (
        f"postgresql+psycopg://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}"
        f"@{os.getenv('POSTGRES_HOST')}:{os.getenv('POSTGRES_PORT')}/{os.getenv('POSTGRES_DB')}"
    )

    # Salvar embeddings no PGVector
    print("💿 Saving embeddings to PGVector...")
    vectorstore = PGVector.from_documents(
        documents=documents,
        embedding=embedding,
        connection=connection_string,
        collection_name="pdf_embeddings",
    )
    print_resource_usage("After Saving to PGVector")

    print(f"✅ Document saved with success: {len(documents)} chunks")