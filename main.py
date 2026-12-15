"""Entry: funniest late excuse."""
import os

os.makedirs("/output", exist_ok=True)

line = "I spent twenty minutes arguing with a self-checkout machine about whether I existed."
with open("/output/entry.txt", "w") as f:
    f.write(line + "\n")
print(open("/output/entry.txt").read(), end="")