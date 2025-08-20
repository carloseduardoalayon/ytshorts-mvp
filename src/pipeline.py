# src/pipeline.py
import pandas as pd
from .captions import fetch_captions
from .windowing import build_windows
from .scoring import score_segment

def analyze_video(url: str, top_k=10):
    caps = fetch_captions(url)
    windows = build_windows(caps)
    for w in windows:
        w["score"] = score_segment(w["text"], w["seconds"])
    df = pd.DataFrame(windows).sort_values("score", ascending=False)
    # deduplicación ligera: evitar solapamientos fuertes
    selected = []
    timeline = []
    for _, row in df.iterrows():
        if all(not (row.start < e and row.end > s) for s, e in timeline):
            selected.append(row)
            timeline.append((row.start, row.end))
        if len(selected) >= top_k: break
    return pd.DataFrame(selected)[["start","end","seconds","score","text"]]
