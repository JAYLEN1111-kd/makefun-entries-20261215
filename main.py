import os

ENTRY = "Sorry I'm late — my cat sat on my clean shirt, then my backup shirt, then stared at me like I was the one running a laundry-based delay scheme."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(ENTRY)
print(ENTRY)
