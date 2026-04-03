from fastapi import FastAPI
from backend.rag import rag_agent
from backend.data_models import Prompt

# 🔹 Initialize FastAPI app
app = FastAPI()


# 🔹 Simple test route to check if server is running
@app.get("/test")
async def test():
    return {"test": "hello"}


# 🔹 Main RAG endpoint
@app.post("/rag/query")
async def query_documentation(query: Prompt):
    # Debug log to see incoming query in terminal
    print("Received query:", query.prompt)

    # 🔹 Handle empty input
    if not query.prompt:
        return {"error": "Prompt is empty"}

    # 🔹 Call RAG agent (retrieval + LLM generation)
    result = await rag_agent.run(query.prompt)

    # 🔹 Return structured response (RagResponse)
    return result.output