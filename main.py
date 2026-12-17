import os

LINE = (
    "Dear team, thank you for a wonderful database. I have deleted it by "
    "accident and I am dreadfully sorry. Biscuits are by the server rack; "
    "I shall be in the recycle bin if needed."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
