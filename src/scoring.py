# src/scoring.py
import re
import numpy as np

HOOK_WORDS = set("""
why secret mistake shocking how to step-by-step truth nobody tells don't never simple quick easy 
hack free save proven avoid best worst hidden myth reveal stop start boost grow
por qué secreto error impactante cómo paso a paso verdad nadie te dice no nunca simple rápido fácil
truco gratis ahorra probado evita mejor peor oculto mito revela detén empieza impulsa crece
""".split())

def normalize_text(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip().lower())

def hook_density(text: str) -> float:
    tokens = re.findall(r"[a-záéíóúñü]+", normalize_text(text))
    if not tokens: return 0.0
    hits = sum(1 for t in tokens if t in HOOK_WORDS)
    return hits / len(tokens)

def punctuation_boost(text: str) -> float:
    return 0.2 * (text.count("?") + text.count("!"))

def numbers_boost(text: str) -> float:
    return 0.15 if re.search(r"\b\d+\b", text) else 0.0

def length_penalty(seconds: float) -> float:
    # preferimos 15–45s, penaliza fuera del rango
    if 15 <= seconds <= 45: return 0.0
    # penalización suave
    return min(abs(seconds-30)/60, 0.4)

def score_segment(text: str, seconds: float) -> float:
    base = 1.5*hook_density(text) + punctuation_boost(text) + numbers_boost(text)
    return max(0.0, base - length_penalty(seconds))
