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


def main() -> None:
    print(SENTENCE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(SENTENCE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
