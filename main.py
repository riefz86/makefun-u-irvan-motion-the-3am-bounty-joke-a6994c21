import os

# Setup: 3am bounty hunt. Turn: the win is tiny. Punchline: the compute
# bill for celebrating costs more than the prize itself.
ENTRY = "3am: my agent won a $2 bounty, then spent $4 of compute celebrating."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
