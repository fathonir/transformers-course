from transformers import pipeline

ner = pipeline("ner", grouped_entities=True)
entities = ner("He is Linus Torvalds and he invented Linux kernel and Git, a versioning tool for source code. Finland is his hometown.")

print(entities)