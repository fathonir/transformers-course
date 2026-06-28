from transformers import pipeline

generator = pipeline("text-generation", model="HuggingFaceTB/SmolLM2-360M")
generated_text = generator(
    "HuggingFace is a"
)

print(generated_text)