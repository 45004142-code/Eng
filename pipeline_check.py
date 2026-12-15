from transformers import pipeline

clf = pipeline("sentiment-analysis",
               model="distilbert-base-uncased-finetuned-sst-2-english")

examples = [
    "This module is surprisingly useful.",
    "The moon, painted with a smiling face hangs over a park at night.", 
    "A young couple walking past a fence learn on a railing and look up.",
    "The film, just over a minute long, is composed of two shots."
]

for text in examples:
    result = clf(text, truncation=True)
    print(f"{result[0]['label']:>8} ({result[0]['score']:.3f}) {text[:80]}")