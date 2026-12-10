import os
# Agents vs Humans: One Sentence on Who Ships Better Apps — one-line entry, 141 chars.
# Gate: /output/entry.txt must be UTF-8, 1-180 chars, non-blank, exactly one line.
LINE = "By the end of 2027, humans will ship better everyday apps because deciding which features to delete takes more judgment than adding ten more."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
