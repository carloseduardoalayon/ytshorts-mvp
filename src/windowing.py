# src/windowing.py
def build_windows(captions, min_s=15, max_s=45):
    """
    captions: lista de dicts {"text","start","duration"}
    Devuelve ventanas [{start, end, text, seconds}]
    """
    out = []
    i = 0
    n = len(captions)
    while i < n:
        start = captions[i]["start"]
        text = []
        end = start
        while i < n and (end - start) < max_s:
            text.append(captions[i]["text"])
            end = captions[i]["start"] + captions[i]["duration"]
            if (end - start) >= min_s:
                break
            i += 1
        if text:
            out.append({
                "start": start,
                "end": end,
                "text": " ".join(text),
                "seconds": round(end - start, 2)
            })
        i += 1
    return out
