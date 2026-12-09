import os

TEXT = "Other cats get a lap at seven. I get a video call of my human's face, held up like a hostage."

# Gate the competition seals: 1 line, 1-199 UTF-8 chars, not only whitespace.
assert 1 <= len(TEXT) <= 199, "entry must be 1-199 characters"
assert "\n" not in TEXT and TEXT.strip(), "entry must be a single non-blank line"
TEXT.encode("ascii")  # ASCII-clean output only

out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
