import re
import string
# ============== FONCTION DE PRÉTRAITEMENT ==============
def preprocess_text(text):
    """Prétraite le texte avant prédiction"""
    # convert to str
    text = str(text)                   
    text = text.lower()                 
    text = re.sub(r'http\S+|www\S+|https\S+', '', text) # Suppression des URLs
    text = re.sub(r'\S+@\S+', '', text) # Suppression des adresses email
    text = re.sub(r"[^a-zàâçéèêëîïôûùüÿñæœ\s]", " ", text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

