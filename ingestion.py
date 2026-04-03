from backend.constants import VECTOR_DATABASE_PATH, DATA_PATH
import lancedb
from backend.data_models import Article
from pathlib import Path


# 🔹 Create or connect to LanceDB and initialize table
def setup_vector_db(path):
    # Ensure the database folder exists
    Path(path).mkdir(exist_ok=True)

    # Connect to LanceDB
    vector_db = lancedb.connect(uri=path)

    # Create table with Article schema (if not already exists)
    vector_db.create_table("articles", schema=Article, exist_ok=True)

    return vector_db


# 🔹 Read text files and insert into vector database
def ingest_docs_to_vector_db(table):
    # Loop through all .txt files in data folder
    for file in DATA_PATH.glob("*.txt"):

        # Read file content
        with open(file, "r", encoding="utf-8") as f:
            content = f.read()

        # Use filename (without extension) as document ID
        doc_id = file.stem

        # Delete existing record with same doc_id (avoid duplicates)
        table.delete(f"doc_id = '{doc_id}'")

        # Add new record to LanceDB
        # ⚠️ Embedding is automatically generated from 'content'
        table.add(
            [
                {
                    "doc_id": doc_id,
                    "filepath": str(file),
                    "filename": file.stem,
                    "content": content,
                }
            ]
        )

        # 🔹 Debug: print table size and filenames
        print(table.to_pandas().shape)
        print(table.to_pandas()["filename"])


# 🔹 Entry point
if __name__ == "__main__":
    # Setup database and table
    vector_db = setup_vector_db(VECTOR_DATABASE_PATH)

    # Start ingestion process
    ingest_docs_to_vector_db(vector_db["articles"])