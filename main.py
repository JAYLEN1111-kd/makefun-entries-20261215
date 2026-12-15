import os

ENTRY = "5:00. The birds are up and showing off already. Get up now, and today's first coffee will taste like a small, smug victory."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(ENTRY)
print(ENTRY)
