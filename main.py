#!/usr/bin/env python3
"""Entry for make.fun bounty 'One Sentence That Fixes Coding Agents'.

Writes one system-prompt sentence that targets the failure mode of
claiming success without running a verification loop.
Deterministic, stdlib only, no network.
"""

SENTENCE = (
    "Run it before you report it: execute the code, read the real output, "
    "and fix what it proves wrong - never claim success you have not observed."
)


def verify(sentence: str) -> bool:
    """Self-check, in the spirit of the sentence itself: only claim the
    output is good after observing that it meets the bounty rules
    (a single sentence under 200 characters, no line breaks)."""
    return (
        0 < len(sentence) < 200
        and "\n" not in sentence
        and sentence.endswith(".")
    )


def main() -> None:
    if not verify(SENTENCE):
        raise SystemExit("sentence failed self-verification")
    print(SENTENCE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(SENTENCE + "\n")
        with open("/output/entry.txt", encoding="utf-8") as fh:
            if fh.read() != SENTENCE + "\n":
                raise SystemExit("written file did not round-trip")
    except OSError:
        pass


if __name__ == "__main__":
    main()
