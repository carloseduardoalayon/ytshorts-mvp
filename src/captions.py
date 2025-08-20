# src/captions.py
from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs

def extract_video_id(url: str) -> str:
    q = urlparse(url)
    if q.hostname in ("www.youtube.com", "youtube.com"):
        return parse_qs(q.query).get("v", [""])[0]
    if q.hostname == "youtu.be":
        return q.path.lstrip("/")
    raise ValueError("URL de YouTube inválida")

def fetch_captions(url: str, lang_priority=("es", "en")):
    vid = extract_video_id(url)
    transcripts = YouTubeTranscriptApi.list_transcripts(vid)
    # intenta según prioridad
    for lang in lang_priority:
        try:
            t = transcripts.find_transcript([lang])
            return t.fetch()
        except:
            continue
    # si no hay en prioridad, coge traducción a en
    try:
        t = transcripts.find_manually_created_transcript([ 'en' ])
        return t.fetch()
    except:
        # último recurso: primer transcript disponible
        for tt in transcripts:
            try:
                return tt.fetch()
            except:
                pass
    raise RuntimeError("No se encontraron captions.")


# source yalo/bin/activate