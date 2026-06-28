from transformers import pipeline

unmasker = pipeline("fill-mask")
unmasked = unmasker("<mask> is a modern language that most programmers used until now.", top_k=3)

print(unmasked)