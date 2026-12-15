import os

ENTRY = "Sorry the report is late — I opened it Monday, panicked quietly until Thursday, then wrote the whole thing in one heroic 40-minute sprint this morning. That is also, honestly, how most of my 'all week' tasks get done."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(ENTRY)
print(ENTRY)
