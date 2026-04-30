from bs4 import BeautifulSoup
import uuid, re
from .utils import save_json, now

def extract_content(raw):
    results = []

    for item in raw:
        soup = BeautifulSoup(item["html"], "html.parser")

        title = soup.title.text if soup.title else "No Title"
        paragraphs = [p.text for p in soup.find_all("p")]
        body = " ".join(paragraphs)[:2000]

        numbers = re.findall(r'\d+\.?\d*%?', body)

        results.append({
            "content_id": str(uuid.uuid4()),
            "source_url": item["url"],
            "source_name": item["url"].split("/")[2],
            "content_type": "article",
            "title": title,
            "body": body,
            "published_at": None,
            "extracted_at": now(),
            "numerical_data": [
                {
                    "label": "number",
                    "value": n,
                    "unit": "%",
                    "source_span": n
                } for n in numbers[:5]
            ]
        })

    save_json("outputs/extracted_content.json", results)
    return results