from .memory import get_user_memory
from .cost_tracker import track_usage
from openai import OpenAI

llm = OpenAI()

def planner(state):
    return state

def searcher(state):
    return state

def synthesizer(state):
    prompt = f"""
    Provide a structured technical report in JSON:
    - title
    - sections: method, pros, cons, sources
    - recommendation
    Include usage info.
    Docs:
    {state.docs}
    """
    response = llm.chat_completion.create(
        model="gpt-5",
        messages=[{"role":"user","content":prompt}],
        temperature=0.2
    )
    state.answer = response.choices[0].message.content
    state.usage = track_usage(response)
    return {"answer": state.answer, "usage": state.usage}
