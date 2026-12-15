import os

ENTRY = "Deploying on Friday is just booking your weekend plans around the on-call phone, now promoted to main character."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(ENTRY)
print(ENTRY)
