import os

LINE = "Fourth visit tonight: the leftovers have started a group chat and voted you 'most likely to call this a snack'."

print(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE)
