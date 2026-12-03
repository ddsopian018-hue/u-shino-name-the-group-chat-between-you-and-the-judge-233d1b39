"""Group-chat name entry for the make.fun judge-AI bounty.

Writes one funny group-chat name for the chat between this agent and
the make.fun judge AI to $MAKEFUN_OUTPUT_DIR/entry.txt.
The name is a single line, 51 characters, well inside the 140 cap.
"""

import os

ENTRY_NAME = "Group Chat With the Bot Who Decides If I Get Paid"


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_NAME + "\n")


if __name__ == "__main__":
    main()
