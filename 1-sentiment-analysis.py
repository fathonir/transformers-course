from transformers import pipeline

classifier = pipeline("sentiment-analysis")
sentiment = classifier("I hate you")

print(sentiment)