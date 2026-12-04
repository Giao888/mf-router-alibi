"""The router's alibi, in one line — a make.fun entry.

Writes the alibi line to entry.txt.
"""
import os

TEXT = "I didn't drop the meeting — I saw your boss's face freeze mid-sentence and decided the call had peaked."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
