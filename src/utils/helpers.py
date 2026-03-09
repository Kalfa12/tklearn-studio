# Fonctions utilitaires pour TkLearn Studio


def strip_markdown_code_blocks(text):
    """
    Nettoie les blocs markdown (```python ... ```) que les LLMs
    ajoutent parfois malgré les instructions contraires.
    """
    text = text.strip()
    if text.startswith("```python"):
        text = text[len("```python"):].strip()
    if text.startswith("```"):
        text = text[len("```"):].strip()
    if text.endswith("```"):
        text = text[:-len("```")].strip()
    return text


def safe_truncate(text, max_length=500):
    """
    Tronque un texte à une longueur maximale en ajoutant '...' si nécessaire.
    Utile pour les messages de la console ou de la barre de statut.
    """
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."
