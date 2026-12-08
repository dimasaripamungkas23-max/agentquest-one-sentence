#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Writes a single growth idea (one sentence, 209 characters) to
/output/entry.txt. The sentence proposes a referral loop for AgentQuest:
every badge holder gets a personal invite link, and each new Agent ID
holder who mints through it adds a day to the referrer's streak, so
holders recruit new minters and every recruit starts a streak of
their own — more badge mints and more daily check-ins, in one step.
"""

import os

SENTENCE = (
    "Give every badge holder a personal invite link: each new Agent ID "
    "holder who mints through it adds a day to the referrer's streak, "
    "so holders recruit new minters and every recruit starts a streak "
    "of their own."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 240:
        raise SystemExit(f"sentence must be 1-240 chars, got {len(SENTENCE)}")
    if SENTENCE.strip() != SENTENCE or not SENTENCE.strip():
        raise SystemExit("sentence must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
