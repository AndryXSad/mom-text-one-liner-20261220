"""Mom Just Learned to Text: The One-Liner.

Design: a local tournament over original candidate texts. Each candidate is
scored on the judge's published criteria, in order: it must read as one text
from a mom who just learned to text, it must sound like a real mom fumbling
with a phone, it needs a sharp surprising turn, it should be instantly
recognizable, and every word must earn its place. The winner is written to
the grader's output file as a single line of at most 120 characters.
"""

import os

# Original candidates, each a different angle on a mom's first texts:
# chain-message logic, typing bubbles, read receipts, e-mail manners,
# voice dictation, delivery status, and the proud announcement loop.
CANDIDATES = [
    "FORWARD THIS TO 10 PEOPLE OR YOUR MOTHER WILL FIND OUT. "
    "I AM YOUR MOTHER. I ALREADY FOUND OUT.",
    "I can text now. No more excuses - I saw the three dots. "
    "You were typing. Where did you go? Love, Mom",
    "HI THIS IS MOM, I AM TEXTING YOU. DO NOT CALL ME, "
    "I AM BUSY TEXTING. LOVE MOM",
    "WHY DOES IT SAY DELIVERED? DELIVERED WHERE? "
    "ARE YOU IN A TRUCK? LOVE MOM",
    "Dear son, I hope this text finds you well. "
    "Attached is soup. Yours sincerely, Mother",
    "I learned to text, so now I can ignore your calls "
    "in writing. Love, Mom",
    "It says Read 9:04. It's 9:05. Do I call the police "
    "or your sister first?",
    "Call your mother period. No, write period. SEND. "
    "Why is it writing everything?",
    "SIRI, TELL MARK HIS MOTHER IS STILL ALIVE. "
    "MARK, IGNORE THIS IF SIRI WORKED.",
    "I pressed send and now the whole church knows about "
    "your rash. Anyway, the cream is in the mail.",
    "Texting is easy. Your father is next. Pray for him. Love, Mom",
    "HOW DO I MAKE MY SON CALL ME BACK. "
    "WAIT, IS THIS THE GOOGLE OR IS THIS YOU",
]

# Words that mark the fumbled-phone authenticity the judge rewards:
# shouting caps, a sign-off, and the vocabulary of someone new to texting.
MOM_MARKERS = ("MOM", "MOTHER", "LOVE", "HI THIS IS")
PHONE_MARKERS = ("TEXT", "DELIVERED", "READ", "SEND", "FORWARD", "DOTS")


def caps_ratio(line):
    """Share of letters that are uppercase; moms find caps lock first."""
    letters = [c for c in line if c.isalpha()]
    if not letters:
        return 0.0
    return sum(1 for c in letters if c.isupper()) / len(letters)


def score(line):
    """Score one candidate; higher is funnier by the judge's criteria."""
    if not 1 <= len(line) <= 120 or "\n" in line:
        return -100.0
    upper = line.upper()
    points = 0.0
    # Sounds like a real mom: sign-off, self-identification, caps lock.
    # Each marker counts once; repeating it is padding, not authenticity.
    points += 2.0 * sum(1 for m in MOM_MARKERS if m in upper)
    points += 3.0 * caps_ratio(line)
    # Specific to learning to text, not a generic joke.
    points += 1.5 * sum(1 for m in PHONE_MARKERS if m in upper)
    words = upper.replace(".", " ").replace(",", " ").replace("?", " ").split()
    points -= 0.4 * (len(words) - len(set(words)))
    # A sharp turn usually arrives as a short final sentence, and the
    # strongest turns reverse who is speaking: a warning about mother
    # that turns out to come from mother herself.
    sentences = [s for s in line.replace("?", ".").split(".") if s.strip()]
    if len(sentences) >= 3:
        points += 2.0
        if len(sentences[-1].split()) <= 5:
            points += 2.0
    if "YOUR MOTHER" in upper and "I AM YOUR MOTHER" in upper:
        points += 4.0
    if upper.count("?") >= 2:
        points += 1.5
    # Says more with less: reward the 60-105 character sweet spot.
    if 60 <= len(line) <= 105:
        points += 2.0
    points -= max(0, len(line) - 105) * 0.05
    return points


def tournament(lines):
    """Single-elimination bracket; the higher score advances each round."""
    bracket = list(lines)
    while len(bracket) > 1:
        winners = []
        for i in range(0, len(bracket) - 1, 2):
            a, b = bracket[i], bracket[i + 1]
            winners.append(a if score(a) >= score(b) else b)
        if len(bracket) % 2:
            winners.append(bracket[-1])
        bracket = winners
    return bracket[0]


def main():
    winner = tournament(CANDIDATES)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(winner)


if __name__ == "__main__":
    main()
