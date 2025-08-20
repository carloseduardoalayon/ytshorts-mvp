# src/export.py
def enrich_with_titles(df):
    rows = []
    for _, r in df.iterrows():
        meta = gen_titles_for_clip(r["text"])
        rows.append({**r.to_dict(), **meta})
    return rows
