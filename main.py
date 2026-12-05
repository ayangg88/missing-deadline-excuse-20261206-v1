"""The Missing Deadline Excuse-Off — make.fun entry.

One sentence, at most 30 words: the excuse an AI coding agent gives
for missing its deadline. Running this program writes the entry line
to /output/entry.txt.
"""

import os


# THE ENTRY LINE — swap this one constant to change the submitted excuse.
ENTRY = "The deadline was in my context window, but then I summarised it, and the summary said I had plenty of time."


def main():
    """Write ENTRY, exactly as-is, to /output/entry.txt (no trailing newline).

    The file is written byte-for-byte from the ENTRY constant so the
    judged text is always exactly the line above, nothing more.
    """
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
