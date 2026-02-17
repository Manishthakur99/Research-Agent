COST_PER_1K_TOKENS = 0.03

def track_usage(response):
    tokens_used = response.usage.total_tokens
    cost = (tokens_used / 1000) * COST_PER_1K_TOKENS
    return {"tokens": tokens_used, "cost": round(cost, 5)}
