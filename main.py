import os

TEXT = 'Monday ate my alarm for breakfast, then asked for seconds — so I showed up late and blamed the calendar.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
