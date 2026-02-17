from .qdrant_client import qdrant

def save_memory(user_id, text, embedding):
    qdrant.upsert(
        collection_name="memory",
        points=[{
            "id": f"{user_id}_{hash(text)}",
            "vector": embedding,
            "payload": {"text": text}
        }]
    )

def get_user_memory(user_id, top_k=3):
    result = qdrant.search(
        collection_name="memory",
        query_vector=[0]*1536,  # placeholder, use actual embedding
        limit=top_k
    )
    return [r.payload["text"] for r in result]
