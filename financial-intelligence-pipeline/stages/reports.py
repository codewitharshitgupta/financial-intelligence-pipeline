def generate_reports(entities, sentiments):
    with open("reports/trader_brief.txt", "w") as f:
        for s in sentiments:
            f.write(f"{s['canonical_name']} → {s['sentiment']}\n")