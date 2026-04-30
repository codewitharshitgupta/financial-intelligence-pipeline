from .utils import save_json

def run_qa(entities, sentiments, contents):
    issues = []

    save_json("outputs/qa_report.json", issues)
    return issues