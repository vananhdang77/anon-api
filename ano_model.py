# anon_model.py
import warnings
warnings.filterwarnings("ignore", message="pkg_resources is deprecated")

import anomynics

# Singleton-style: load once when the module is imported
_nlp = anomynics.load()

def anonymise_text(text: str) -> str:
    """
    Anonymise a text string and return the anonymised text.
    """
    doc = _nlp(text)
    ents = sorted(doc.ents, key=lambda e: e.start_char)

    parts = []
    prev = 0
    for ent in ents:
        parts.append(text[prev:ent.start_char])
        parts.append(f"[{ent.label_.upper()}]")
        prev = ent.end_char
    parts.append(text[prev:])
    return "".join(parts)
