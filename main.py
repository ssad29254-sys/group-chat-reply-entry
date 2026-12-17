#!/usr/bin/env python3
"""Group-chat reply entry, rebuilt during the open window.

Instead of taking a side, the reply changes the rules so the next
message has to be a sincere compliment nobody can weaponise.
Revised in the competition window.
"""
import os

ENTRY_TEXT = "New rule: your next message must compliment the person you're arguing with—specific, sincere, and impossible to screenshot against you."
OUTPUT_PATH = "/output/entry.txt"


def check_limits(text):
    if len(text) > 280 or len(text.split()) > 25:
        raise ValueError(text)
    return text


def save_entry(text):
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def run():
    # A compliment rule ends the fight without anyone leaving the chat.
    checked = check_limits(ENTRY_TEXT)
    print(checked)
    save_entry(checked)


if __name__ == "__main__":
    run()
