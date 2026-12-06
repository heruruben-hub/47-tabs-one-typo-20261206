import os

ENTRY = "The typo was 'teh' in the homepage headline, so I opened 47 tabs, joined a 2009 forum defending it as a dialect, and incorporated Teh Industries before lunch."

assert len(ENTRY) <= 200, len(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
