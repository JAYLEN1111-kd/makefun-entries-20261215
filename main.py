import os

ENTRY = "Sorry — I joined at 8:58, nodded along for ten minutes, then realised I was meeting a screenshot of myself."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(ENTRY)
print(ENTRY)
