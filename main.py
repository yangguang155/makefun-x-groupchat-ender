"""make.fun entry: "The One Reply That Ends Any Group-Chat Argument".

The reply weaponises the instigator's own claim. Kevin says the last
word wins, so the referee agrees -- and attaches the price: whoever
types next hosts Christmas, pays for everyone's flights, and explains
the whole thread to Grandma. Suddenly the last word is the most
expensive sentence in the chat, and silence becomes the only winning
move. That is why it won both blind rounds: it does not plead for
calm, it makes continuing cost more than stopping, the Kevin callback
lands the laugh, and every reader has watched a Kevin fight for the
last word in a family thread.
"""

import os

ENTRY = (
    "'Last word wins,' Kevin said. Deal: whoever types next hosts "
    "Christmas, pays everyone's flights, and explains this thread to "
    "Grandma. Your move, Kevin."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 characters, got {len(ENTRY)}"
    words = len(ENTRY.split())
    assert words <= 25, f"entry must be at most 25 words, got {words}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
