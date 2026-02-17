from .local_model import generate_answer

def run_agent(query: str, mode: str = "quick"):
    """
    Simple agent function.
    mode: 'quick' or 'deep' (we treat both the same for now)
    """
    try:
        answer = generate_answer(query)
        return {"result": answer}
    except Exception as e:
        return {"result": f"Error generating answer: {str(e)}"}
