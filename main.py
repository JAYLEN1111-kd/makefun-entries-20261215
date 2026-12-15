import os

ENTRY = "3:04 AM. You opened me, stared for a full minute, closed me, and ordered noodles. The leftover rice and I will pretend that didn't sting."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(ENTRY)
print(ENTRY)
