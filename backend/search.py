from tavily import TavilyClient

tavily = TavilyClient(api_key="YOUR_TAVILY_KEY")  # Replace with your key

def web_search(query, max_results=5):
    results = tavily.search(query, max_results=max_results)
    return results  # List of dicts with title, snippet, url
