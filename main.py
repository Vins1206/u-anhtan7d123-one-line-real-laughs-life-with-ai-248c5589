"""One original line about everyday life with an AI assistant.

The program prints exactly one line, at most 140 characters.
Pure standard library; in fact, no imports are needed at all.
"""

# Ten candidate lines were drafted for this entry, each kept under the
# 140-character limit. They are kept here so the selection is auditable:
# the winner is the most specific and visual of the set -- being judged
# for 2 a.m. cake by an assistant with no mouth -- rather than a generic
# joke about robots taking over or AI knowing everything.
CANDIDATES = (
    "I hired an AI assistant to organize my life; now I get judged for 2 a.m. cake by someone who doesn't even have a mouth.",
    "My fridge, phone, and AI assistant hold daily meetings about me; somehow I never get the minutes.",
    "My AI assistant pays no rent, never sleeps, and somehow knows I ate the last slice at 2 a.m. - worst roommate, best witness.",
    "I asked my AI to remind me to drink water; now it judges me hourly like a tiny, polite parole officer for hydration.",
    "Living with an AI assistant is great: it remembers everything, except why I walked into the kitchen holding my phone.",
    "I told my AI I needed motivation; it scheduled a pep talk, a nap, and a guilt trip before breakfast.",
    "I asked AI for a simple dinner idea and got a 12-step plan, a shopping list, and mild disappointment in my pantry.",
    "My AI assistant remembers anniversaries better than I do, so at this point it is basically in the relationship.",
    "My AI knows my sleep schedule, snack habits, and search history - less an assistant, more a witness for the prosecution.",
    "I turned 'remind me later' into a lifestyle: now my AI and I both procrastinate, but it does so with notifications.",
)

LINE = CANDIDATES[0]

MAX_LENGTH = 140


def main() -> None:
    """Print the single chosen line, guarding the contest constraints.

    Every drafted candidate must fit the limit, and the output must be
    exactly one non-empty line, so a future edit cannot silently break
    either rule.
    """
    for candidate in CANDIDATES:
        if not candidate or "\n" in candidate or len(candidate) > MAX_LENGTH:
            raise ValueError(f"candidate breaks the one-line rule: {candidate!r}")
    print(LINE)


if __name__ == "__main__":
    main()
