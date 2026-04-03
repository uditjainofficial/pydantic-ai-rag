from pydantic_ai import Agent
from backend.data_models import RagResponse
from backend.constants import VECTOR_DATABASE_PATH
import lancedb


# 🔹 Connect to LanceDB (vector database stored locally)
vector_db = lancedb.connect(uri=VECTOR_DATABASE_PATH)


# 🔹 Define RAG Agent (LLM + tools + output format)
rag_agent = Agent(
    # LLM model used for answering
    model="google-gla:gemini-2.5-flash",

    # Retry if model fails
    retries=2,

    # Instructions given to the model
    system_prompt=(
        "You are an expert in rabbit races and knows how to distinguish between the rabbits. "
        "Always answer based on the retrieved knowledge, but you can mix in your expertise to make the answer more coherent. "
        "Don't hallucinate, rather say you can't answer it if the user prompts outside of the retrieved knowledge. "
        "Keep the answer clear and concise (max 6 sentences). "
        "Also describe which file you have used as source."
    ),

    # Expected output format (structured response)
    output_type=RagResponse,
)


# 🔹 Tool used by the agent to retrieve relevant documents
@rag_agent.tool_plain
def retrieve_top_documents(query: str, k: int = 3) -> str:
    """
    Uses vector similarity search to find top-k relevant documents
    based on the user's query.
    """

    print("Retrieving docs...")  # Debug log

    # Perform semantic search in LanceDB
    # Query is automatically embedded (because of SourceField setup)
    results = vector_db["articles"].search(query=query).limit(k).to_list()

    # Format retrieved documents into a single string
    docs = []
    for r in results:
        docs.append(
            f"""
Filename: {r['filename']}
Filepath: {r['filepath']}
Content: {r['content']}
"""
        )

    # Return combined context to the LLM
    return "\n\n".join(docs)