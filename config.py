import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Gemini Configuration
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    
    # Embedding Model Configuration
    EMBEDDING_MODEL = 'all-MiniLM-L6-v2'
    
    # Chunking Configuration
    CHUNK_SIZE = 300  # tokens
    CHUNK_OVERLAP = 50  # tokens
    
    # Retrieval Configuration
    TOP_K_RETRIEVAL = 5
    
    # Vector Database Configuration
    VECTOR_DB_PATH = './vector_store'
    
    # Document Processing
    SUPPORTED_FORMATS = ['.txt', '.md', '.pdf']
    
    # LLM Configuration
    LLM_MODEL = 'gemini-2.0-flash'
    MAX_TOKENS = 1000
    TEMPERATURE = 0.1