from .utils import save_json

PATTERNS = {
    "currency_pair": ["EUR/USD", "USD/JPY"],
    "central_bank": ["Federal Reserve", "IMF"],
    "currency": ["USD", "EUR"]
}

def extract_entities(contents):
    entities = {}

    for c in contents:
        text = c["body"].lower()

        for etype, words in PATTERNS.items():
            for w in words:
                if w.lower() in text:
                    eid = w.lower().replace("/", "_")

                    if eid not in entities:
                        entities[eid] = {
                            "entity_id": eid,
                            "canonical_name": w,
                            "entity_type": etype,
                            "aliases": [w],
                            "source_mentions": [],
                            "resolution_confidence": 0.7
                        }

                    entities[eid]["source_mentions"].append({
                        "content_id": c["content_id"],
                        "source_url": c["source_url"],
                        "mention_text": w,
                        "source_span": w
                    })

    result = list(entities.values())
    save_json("outputs/entities.json", result)
    return result


def resolve_entities(entities):
    return entities