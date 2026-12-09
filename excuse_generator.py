#!/usr/bin/env python3
"""Excuse Generator - funny, believable excuses for being late or missing things."""
import argparse, random

EXCUSES = {
    "late": ["My alarm decided to take a day off too.", "Traffic was so bad even the GPS gave up.",
        "My dog hid my shoes. All of them.", "I got stuck behind a tractor for 20 minutes.",
        "The lift stopped between floors and I had to wait for rescue."],
    "homework": ["My little cousin drew on it and it became modern art.",
        "I finished it, but then my laptop updated and ate the file.",
        "The Wi-Fi went down right as I was about to submit it.",
        "I left it on the bus. The bus left the city."],
    "work": ["My internet dropped during the most important call of the day.",
        "My laptop chose today to install a 3-hour update.",
        "There was a power cut in my whole street this morning."],
    "gym": ["My muscles are still recovering from last time. Science.",
        "My gym clothes were in the wash. All of them. At once.",
        "I did a workout in my head. It was intense."],
    "general": ["Mercury is in retrograde, and so am I.", "I was abducted by chores.",
        "My phone died, my charger died, and my backup charger is missing."],
}

def generate(category="general", count=3, seed=None):
    if seed is not None:
        random.seed(seed)
    pool = EXCUSES.get(category, EXCUSES["general"])
    return random.sample(pool, min(count, len(pool))) if count <= len(pool) else [random.choice(pool) for _ in range(count)]

def main():
    p = argparse.ArgumentParser(description="Generate funny excuses.")
    p.add_argument("--category", choices=list(EXCUSES), default="general")
    p.add_argument("--count", type=int, default=3)
    p.add_argument("--seed", type=int, default=None)
    args = p.parse_args()
    print(f"Excuse Generator  |  category: {args.category}\n" + "-" * 45)
    for i, e in enumerate(generate(args.category, args.count, args.seed), 1):
        print(f"{i}. {e}")
    print("\nUse responsibly - and maybe just be on time next time!")

if __name__ == "__main__":
    main()
