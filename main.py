import os

LINE = (
    "I deploy on Friday for the thrill of production RSVPing to my weekend "
    "and bringing the entire on-call roster as a plus-one."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
