import os
from groq import GroqClient

# Initialize Groq client
api_key = os.environ.get("GROQ_API_KEY")
if not api_key:
    raise ValueError("Groq API key not set. Add it to your .env file.")

client = GroqClient(api_key=api_key)

def quick_answer(query: str) -> str:
    try:
        response = client.completions.create(
            model="gpt-3.5-turbo",  # free Groq-compatible model
            prompt=query,
            max_tokens=500
        )
        # Groq response is slightly different
        return response.choices[0].text
    except Exception as e:
        print("Quick pipeline error:", str(e))
        return f"Error generating answer: {str(e)}"
