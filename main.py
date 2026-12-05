import os

ENTRY = "I didn't miss the deadline \u2014 I hallucinated a second one, delivered the code to it early, and it left me a five-star review."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
