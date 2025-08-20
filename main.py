# src/main.py
import json, pandas as pd
from src.pipeline import analyze_video
from src.export import enrich_with_titles
from src.utils import sec_to_hhmmss

def run(url: str, top_k=8, out_json="segments.json", out_csv="segments.csv"):
    df = analyze_video(url, top_k=top_k)
    records = enrich_with_titles(df)
    # timestamps legibles
    for r in records:
        r["start_hhmmss"] = sec_to_hhmmss(r["start"])
        r["end_hhmmss"]   = sec_to_hhmmss(r["end"])
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    pd.DataFrame(records).to_csv(out_csv, index=False)
    return records
