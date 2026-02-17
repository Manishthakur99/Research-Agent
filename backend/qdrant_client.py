from qdrant_client import QdrantClient
import os

# Connect to Qdrant (memory)
try:
    qdrant = QdrantClient(url=os.environ.get("QDRANT_URL", "http://localhost:6333"))
    print("Qdrant connected")
except Exception as e:
    print("Warning: Could not connect to Qdrant:", str(e))
    qdrant = None

# Example: recreate collection safely
if qdrant:
    try:
        qdrant.recreate_collection(
            collection_name="agent_memory",
            vectors_config={"size": 1536, "distance": "Cosine"}
        )
    except Exception as e:
        print("Qdrant collection error:", str(e))
