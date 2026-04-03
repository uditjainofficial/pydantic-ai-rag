from pydantic import BaseModel, Field
from lancedb.embeddings import get_registry
from lancedb.pydantic import LanceModel, Vector
from dotenv import load_dotenv 

# Load environment variables (for API keys like GOOGLE_API_KEY)
load_dotenv()

# Initialize embedding model (Gemini)
# This model will convert text → vector embeddings automatically
embedding_model = get_registry().get("gemini-text").create(name="gemini-embedding-001")

# Dimension of embedding vector (must match model output)
EMBEDDING_DIM = 3072


# 🔹 LanceDB model (represents each stored document)
class Article(LanceModel):
    # Unique identifier for document
    doc_id: str

    # Full path of the file
    filepath: str

    # Filename without extension
    filename: str = Field(description="the stem of the file i.e. without the suffix")

    # Raw text content of the document
    # SourceField() → automatically used to generate embeddings
    content: str = embedding_model.SourceField()

    # Vector embedding of the content
    # Automatically generated from 'content'
    embedding: Vector(EMBEDDING_DIM) = embedding_model.VectorField()


# 🔹 Input schema (request body for API)
class Prompt(BaseModel):
    # User question
    prompt: str = Field(description="prompt from user, if empty consider prompt as missing")


# 🔹 Output schema (response from RAG system)
class RagResponse(BaseModel):
    # Filename of retrieved document
    filename: str = Field(description="filename of the retrieved file without suffix")

    # Absolute path of retrieved document
    filepath: str = Field(description="absolute path to the retrieved file")

    # Final generated answer from LLM
    answer: str = Field(description="answer based on the retrieved file")