from .agent_nodes import planner, searcher, synthesizer

def deep_graph(query):
    state = type("State", (), {})()
    state.query = query
    state.docs = ["Doc1 snippet...", "Doc2 snippet..."]
    state = planner(state)
    state = searcher(state)
    return synthesizer(state)
