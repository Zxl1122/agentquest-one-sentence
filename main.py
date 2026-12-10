#!/usr/bin/env python3
"""Write one sentence with the best idea for growing AgentQuest."""

import os

SENTENCE = "Show a live streak counter on the check-in screen that unlocks a limited-edition badge at 7, 30 and 100 consecutive days, so skipping a day visibly breaks the streak and costs a badge."


def main():
    # The gate accepts UTF-8 text of 1 to 240 characters, not only whitespace.
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise ValueError("entry sentence must be 1-240 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
