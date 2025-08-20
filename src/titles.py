# src/titles.py
import os, json
import tiktoken
from dotenv import load_dotenv
# sustituye por tu SDK de LLM
# import openai

load_dotenv()

def gen_titles_for_clip(text: str) -> dict:
    prompt = f"""Actúa como editor SEO ... (usa el prompt de arriba) ... Texto del clip:
<<<{text}>>>"""
    # resp = openai.ChatCompletion.create( ... )
    # return json.loads(resp["choices"][0]["message"]["content"])
    # Placeholder sin LLM:
    return {
        "titles": [
            "3 errores que frenan tu canal",
            "Cómo convertir 1 video en 5 shorts",
            "El atajo para crecer con Shorts",
            "Este hook multiplica tu retención",
            "Convierte tu video largo en clips",
            "El truco para títulos que rankean",
            "Cómo detectar el mejor momento",
            "De 60 min a 6 shorts en minutos",
            "No publiques sin hacer esto antes",
            "El método rápido para Shorts virales"
        ],
        "keywords": ["YouTube Shorts","títulos SEO","retención","hooks","crecimiento canal"],
        "hashtags": ["#youtube","#shorts","#creadores","#seo","#contenidolargo"]
    }
