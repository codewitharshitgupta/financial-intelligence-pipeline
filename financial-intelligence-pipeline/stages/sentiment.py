from .utils import save_json, log_llm_call

def score_sentiment(entities, contents):
    results = []

    for e in entities:
        sentiment = "neutral"
        score = 0

        for m in e["source_mentions"]:
            content = next(c for c in contents if c["content_id"] == m["content_id"])
            text = content["body"].lower()

            if "rise" in text:
                sentiment = "bullish"
                score = 0.7
            elif "fall" in text:
                sentiment = "bearish"
                score = -0.7

        results.append({
            "entity_id": e["entity_id"],
            "canonical_name": e["canonical_name"],
            "sentiment": sentiment,
            "sentiment_score": score,
            "confidence": 0.7,
            "evidence": []
        })

    log_llm_call("sentiment")
    save_json("outputs/entity_sentiment.json", results)
    return results