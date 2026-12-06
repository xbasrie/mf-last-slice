import os

TEXT = "I've been sitting here since 6 p.m. watching you all pretend you're full. Even the box is embarrassed for you."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
