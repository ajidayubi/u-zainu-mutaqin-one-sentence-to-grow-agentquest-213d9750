#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Prose: an AgentQuest badge is static once minted, so nothing pulls its
holder back the next day. Give the badge itself a visible frame that
upgrades with the check-in streak -- silver after seven straight daily
check-ins, gold after thirty -- so the badge becomes a status trophy:
people mint it to show it off, and they come back every day to upgrade it.
One idea, tied to the badge and the check-in loop, buildable as a badge
display change plus a streak counter.

Writes that one sentence to /output/entry.txt (1-240 characters).
"""

SENTENCE = (
    "Give every AgentQuest badge a frame that turns silver after seven "
    "straight daily check-ins and gold after thirty, so holders mint the "
    "badge to show it off and check in daily to upgrade it."
)


def main():
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, "sentence must be 1-240 characters"
    assert text.count("\n") == 0, "entry must be a single line"
    out_path = "/output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back what the grader will read and prove it is exactly the
    # sentence: a silent truncation or encoding slip must fail here,
    # never reach the judge.
    written = open(out_path, encoding="utf-8").read()
    assert written == text, "written entry differs from the sentence"
    assert 1 <= len(written) <= 240
    print("wrote %d characters to %s" % (len(text), out_path))


if __name__ == "__main__":
    main()
