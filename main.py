import os

TEXT = "At 1%, I didn't text 'I love you' — I texted my charger 'please hurry' and meant it more."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
