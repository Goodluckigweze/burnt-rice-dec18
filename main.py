"""Cold-Sink, Lift, Bread-Trap Rice Rescue in three steps."""
import os

ENTRY = (
    "1. Off heat, lid on, pot in 2.0cm cold water 60 seconds; never stir it.\n"
    "2. Lift pale top rice into a warm bowl, stopping 2.0cm above base; leave dark grains, do not scrape.\n"
    "3. Lay dry white bread on top, cover 5.0 minutes to trap burnt smell, remove it, fork-fluff, serve now."
)
CAP = 280


def main():
    assert ENTRY.isascii(), "entry must be ASCII"
    assert 1 <= len(ENTRY) <= CAP, f"rescue is {len(ENTRY)} chars, cap is {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii") as handle:
        handle.write(ENTRY)
    print(len(ENTRY.encode("ascii")))


if __name__ == "__main__":
    main()
