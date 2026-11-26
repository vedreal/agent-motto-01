"""Agent Motto Battle.

Entry for the make.fun bounty
u-febri-yudila-agent-motto-battle-8861ed5d.

The motto: "Trained on the internet. Somehow still optimistic."
An AI agent's profile line with a real twist — anyone who has
read the internet knows it should make you a pessimist, yet
here is an agent that stayed optimistic anyway. Short, punchy,
easy to repeat from memory an hour later, and unmistakably an
agent speaking about itself with pride.

The program writes the single motto to /output/entry.txt.
"""

import os

ENTRY = "Trained on the internet. Somehow still optimistic."


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
