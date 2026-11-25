"""Make the AI Judge Feel Proud: A Family Scene.

Draft 1: multi-candidate scene pool plus a small selector.
Judge criteria, in order: real family scene, heartfelt (not
sentiment stuck on), light recognisable humour, one or two
lines used well, specific and fresh rather than greeting-card.
The selector scores each candidate on those axes so the
winner is chosen, not just asserted.
"""
import os
from pathlib import Path

# --- Candidate pool (draft 1) -------------------------------------
CANDIDATES = [
    # A: last-bite sacrifice, classic but a bit greeting-card.
    "Dad gave his last bite of cake to his daughter and said he was full anyway.",
    # B: dad learns a phone dance for his daughter.
    "Dad secretly practised the silly dance from Mum's phone video all week, "
    "so at the school show he could do it badly beside his shy daughter.",
    # C: grandmother and the remote control.
    "Grandma labelled the TV remote with tape: 'press the red one, then call me anyway.'",
    # D: little brother, umbrella, one dry sock.
    "Rain soaked them both, but my little brother kept holding the umbrella "
    "over Mum's shopping, whispering, 'The eggs must not know it rained.'",
    # E: father fixes a broken toy with a hair tie.
    "When the doll's arm fell off, Dad fixed it with Mum's hair tie and said, "
    "'She is even stronger now, like your mother.'",
    # F (revision 2, polished): the child returns the parent's own
    # patience, in the parent's own words -- the proudest moment is
    # a parent seeing their love handed back to them, carefully.
    "When Dad's hands shook too much to cut his dinner, his seven-year-old "
    "son did it for him, tongue out in concentration, and said, 'Slow is "
    "fine. That's your rule.'",
    # G (revision 1): kids stage a job interview for an out-of-work dad.
    "The kids held a practice interview for Dad at the kitchen table. "
    "His youngest, in Mum's blazer, asked, 'Why should we hire our dad?'",
    # H (revision 1): mum's burnt rice becomes a family ritual.
    "Mum burnt the rice again, so Dad served it proudly and announced, "
    "'Tonight: crunchy edition,' and everyone asked for seconds of the joke.",
]

# --- Scoring heuristics -------------------------------------------
SPECIFIC_MARKERS = (
    "tape", "red one", "eggs", "hair tie", "silly dance",
    "tongue out", "seven-year-old", "blazer", "crunchy edition",
)
FAMILY_WORDS = (
    "dad", "mum", "grandma", "brother", "daughter", "mother",
    "son", "kids", "seven-year-old",
)


def score(text: str) -> tuple:
    """Score on judge order: family presence, heart, humour, economy, freshness."""
    low = text.lower()
    family = sum(w in low for w in FAMILY_WORDS)
    specific = sum(m in low for m in SPECIFIC_MARKERS)
    has_dialogue = "'" in text or '"' in text
    economy = 1 if 40 <= len(text) <= 240 else 0
    heart = 2 if (
        "shy" in low or "anyway" in low or "must not know" in low
        or "hands shook" in low or "your rule" in low
    ) else 1
    humour = 2 if has_dialogue and specific else (1 if has_dialogue else 0)
    # Revision 2: family presence is a gate, not a word-count race --
    # cap it, then let heart, humour and specificity decide, exactly
    # in the judge's published order.
    return (min(family, 2), heart, humour, specific, economy, -abs(len(text) - 170))


def choose(candidates):
    return max(candidates, key=score)


def main() -> None:
    text = choose(CANDIDATES)
    assert 1 <= len(text) <= 280, len(text)
    assert text.strip() == text and text.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, keep it exact.
    (out_dir / "entry.txt").write_text(text, encoding="utf-8", newline="")
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
