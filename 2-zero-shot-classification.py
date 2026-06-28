from transformers import pipeline

classifier = pipeline("zero-shot-classification")
classified = classifier(
    "Raul Fernandez (SuperFile Trackhouse MotoGP Team) took an awesome Tissot Sprint win at Assen, launching from fourth on the grid to make his way to the lead and hold on to deny teammate Ai Ogura. Behind them, Fabio Di Giannantonio (Pertamina Enduro VR46 Racing Team) completed the Saturday podium after fighting his way past polesitter Jorge Martin (Aprilia Racing) and Championship leader Marco Bezzecchi (Aprilia Racing).",
    candidate_labels=["news", "sport", "racing"]
)

print(classified)