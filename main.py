import os
text = "SOL $58.30 — wick just under $58.59 24h low: $60.67 01:30 WIB, sellers defend $60, lows 53.02→56.49→58.94 rising, so next low prints just under support, not a $56.49 retest."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
print(text)
