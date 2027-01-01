"""Перевірка повідомлення: python predict.py "текст SMS" """
import sys
from pathlib import Path
import joblib
from textprep import preprocess

if len(sys.argv) < 2:
    sys.exit('Використання: python predict.py "текст повідомлення"')
model = joblib.load(Path(__file__).with_name("spam_model.joblib"))
print("spam" if model.predict([preprocess(" ".join(sys.argv[1:]))])[0] else "ham")
