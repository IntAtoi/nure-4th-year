"""Попередня обробка тексту за етапами з лекції 7."""
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download("stopwords", quiet=True)
STOP = set(stopwords.words("english"))
PS = PorterStemmer()

def preprocess(text):
    text = text.lower()
    text = "".join(ch for ch in text if ch not in string.punctuation)
    return " ".join(PS.stem(w) for w in text.split() if w not in STOP)
