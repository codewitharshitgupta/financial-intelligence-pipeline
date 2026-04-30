from stages.fetch import fetch_content
from stages.extract import extract_content
from stages.normalize import normalize_content
from stages.entities import extract_entities, resolve_entities
from stages.sentiment import score_sentiment
from stages.qa import run_qa
from stages.reports import generate_reports
from stages.cost import generate_cost_report
import json, os

def load_sources():
    with open("sources.json") as f:
        return json.load(f)["sources"]

def run_pipeline():
    print("🚀 Starting Pipeline")

    sources = load_sources()
    print("✅ SOURCES_LOADED")

    raw = fetch_content(sources)
    print("✅ CONTENT_FETCHED")

    extracted = extract_content(raw)
    print("✅ CONTENT_EXTRACTED")

    normalized = normalize_content(extracted)
    print("✅ CONTENT_NORMALISED")

    entities = extract_entities(normalized)
    print("✅ ENTITIES_EXTRACTED")

    resolved = resolve_entities(entities)
    print("✅ ENTITIES_RESOLVED")

    sentiments = score_sentiment(resolved, normalized)
    print("✅ ENTITY_SENTIMENT_SCORED")

    run_qa(resolved, sentiments, normalized)
    print("✅ QA_DONE")

    generate_reports(resolved, sentiments)
    print("✅ REPORTS_GENERATED")

    generate_cost_report()
    print("✅ COST_REPORT_GENERATED")

    print("🎯 PIPELINE COMPLETE")

if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    os.makedirs("reports", exist_ok=True)
    os.makedirs("logs", exist_ok=True)

    run_pipeline()