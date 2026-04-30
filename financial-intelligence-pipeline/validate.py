import os, json

FILES = [
    "outputs/extracted_content.json",
    "outputs/entities.json",
    "outputs/entity_sentiment.json"
]

def validate():
    for f in FILES:
        assert os.path.exists(f), f"{f} missing"

        with open(f) as file:
            json.load(file)

    print("✅ VALIDATION PASSED")

if __name__ == "__main__":
    validate()