from .utils import save_json

def generate_cost_report():
    save_json("outputs/cost_report.json", {
        "estimated_cost": 0.01
    })