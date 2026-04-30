import json, datetime

def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def now():
    return datetime.datetime.utcnow().isoformat()

def log_llm_call(stage):
    log = {
        "stage": stage,
        "timestamp": now()
    }

    with open("logs/llm_calls.jsonl", "a") as f:
        f.write(json.dumps(log) + "\n")