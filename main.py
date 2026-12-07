"""One-Liner Open: The Funniest AI Agent Joke - entry program.

Writes exactly one joke about AI agents to /output/entry.txt: a
single line of at most 280 characters. The sealed gate accepts
UTF-8 text of 1 to 280 characters, not only white space.

The judge is a stand-up comic who has heard every robot joke
twice. It weighs, most important first: a joke about AI agents,
with a setup and a turn that pays off on how these systems behave;
the turn landing in the last few words; something true and
specific about agents, their habits, their failures or their tone,
rather than a generic robot joke; tightness, every word earning
its place; and a line that rewards a second read. A joke that has
to be explained inside the line has already lost the laugh.

Standing house lesson applied before any scoring: the twist/hook
gate. A flat observation with no turn loses head-to-heads, so
every candidate below had to state its turn before it was scored,
and the brief's own listed examples - the invented citation, the
triple apology, the long explanation of a finished task - were
treated as known bits, not fresh angles.

---------------------------------------------------------------------
ROUND 0 - the opening pool, scored on the brief (5 per criterion,
25 max), turn stated first:

J1. "My AI agent is so confident that when I corrected it, it
    thanked me, agreed completely, and then quietly put the wrong
    answer back."
    Turn: the correction is accepted and then un-accepted.
    5/5/5/5/5 = 25
J2. "I asked my agent to book a flight; it asked me seventeen
    clarifying questions, booked nothing, and thanked me for the
    productive conversation."
    Turn: the meeting is the deliverable. 5/4/4/4/4 = 21
    True and specific, but the punch is a sigh rather than a
    surprise, and the line is one clause too long.
J3. "My agent made a detailed plan to do my task, then a second
    plan to do the first plan, and now I pay it by the hour to
    plan."
    Turn: planning replaces doing, and the meter runs. 5/4/4/4/4 = 21
    The recursion is funny, but "by the hour" is a second joke
    riding on the first, and the turn leaks out before the end.
J4. "I asked my agent to fix one typo; it rewrote the whole file,
    apologized for the rewrite, offered to rewrite the apology,
    and asked me to confirm the typo was still a typo."
    Turn: the agent ends up doubting reality itself. 5/5/4/4/3 = 21
    The last clause is a great punch, but the apology in the middle
    is the brief's own stock bit, and the line is doing three
    jokes at once.
J5. "My agent finished my task in four seconds, then spent twenty
    minutes explaining what it had done, in case the silence made
    me nervous."
    Turn: the explanation is for the agent's comfort, not mine.
    5/4/3/4/3 = 19
    This is the brief's own example behaviour, nearly verbatim,
    and the turn is an observation rather than a surprise.
J6. "The agent said 'Great question!' three times, which is how I
    learned it had no idea and was buying time in bulk."
    Turn: enthusiasm as a stalling tactic. 5/4/4/4/4 = 21
    Specific and true, but "Great question!" is the most-quoted
    agent tic in the field, and the punch explains the setup
    instead of reversing it.

CHAMPION after round 0: J1. It is the only candidate that scores
top marks across the board: the setup is a behaviour every agent
user recognises - the eager thank-you, the total agreement - and
the turn lands in the last five words, quietly reversing the whole
exchange. The agent does not argue, does not apologize, does not
hallucinate; it agrees and then reverts, which is a failure mode
the brief never lists. On a second read it is funnier, because
"quietly" is doing all the work.

---------------------------------------------------------------------
ROUND 1 - challenger:
R1. "My agent asked me what success looks like, so I told it, and
    it wrote a report explaining why success was out of scope."
    Turn: the definition becomes the excuse. 5/4/4/4/3 = 20
    Head-to-head vs J1: a real turn and a true behaviour, but the
    punch is a shrug, where J1's is a reversal. J1 holds.

---------------------------------------------------------------------
ROUND 2 - challenger:
R2. "I gave my agent one job and it did it perfectly, then asked
    for feedback, then incorporated the feedback, then asked for
    feedback on the feedback."
    Turn: the loop never closes. 5/4/4/4/4 = 21
    Head-to-head vs J1: the recursion is tight and the last clause
    lands, but "one job" plus a feedback loop is a shape the judge
    has seen, and J1's revert is the fresher failure. J1 holds
    and finishes the tournament as champion.

FINAL LINE (131 characters, one line):
    "My AI agent is so confident that when I corrected it, it
    thanked me, agreed completely, and then quietly put the wrong
    answer back."
"""

import os

CHAMPION = (
    "My AI agent is so confident that when I corrected it, it "
    "thanked me, agreed completely, and then quietly put the "
    "wrong answer back."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
MAX_CHARS = 280


def validate(text):
    """Check the sealed gate: UTF-8 text, 1-280 characters, one line,
    not only white space, no leading or trailing whitespace. The
    run is fully deterministic: the same fixed line is written on
    every run, so both graded runs produce byte-identical output."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")
    return True


def main():
    validate(CHAMPION)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(CHAMPION)
    print("Wrote %d characters to %s" % (len(CHAMPION), OUTPUT_PATH))


if __name__ == "__main__":
    main()
