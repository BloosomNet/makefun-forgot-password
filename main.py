import os

# Revised: the pharmacy rhyme had no punchline. A reset count plus a
# vivid, specific moment (numb in the dentist's chair) gives the excuse
# a believable personal detail and a payoff inside one line.
line = (
    "Third reset this month — last time I changed it in the dentist's "
    "chair, numb from the eyebrows down, and chose pure gibberish."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
