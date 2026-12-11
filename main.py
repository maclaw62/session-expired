"""Your session has expired, please log in again — rewritten as funny
and as painful as it can be. The computer has already forgotten you
exist. One line, under the limit.
"""

import os

LINE = (
    "Your session has expired, so please log in again, re-prove you "
    "are you, and retype the password you just typed, because this "
    "computer has already forgotten you exist."
)


def session_expired() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 166 characters, the session notice that hurts


if __name__ == "__main__":
    session_expired()
