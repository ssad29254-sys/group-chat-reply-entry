#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument entry.

No topic, no apology, no leaving: it changes the game so the next
message must be a sincere compliment, which nobody can screenshot back.
Prints the line and writes /output/entry.txt, the file the scorer reads.
Entry prepared after the competition opened.
Revised in the competition window.
"""
import os
LINE = "New rule: your next message must compliment the person you're arguing with—specific, sincere, and impossible to screenshot against you."
def main() -> None:
    assert len(LINE) <= 280 and len(LINE.split()) <= 25, LINE
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
if __name__ == "__main__":
    main()
