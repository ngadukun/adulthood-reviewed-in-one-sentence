#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — a one-sentence make.fun text entry."""

import os

TEXT = (
    "Adulthood: two stars — the freedom is great, but nobody mentioned "
    "the subscription fees, the 9 a.m. meetings about meetings, or that "
    "your back now comes with a weather forecast."
)


def _output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    print(TEXT)
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
