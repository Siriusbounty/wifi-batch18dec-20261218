"""Wi-Fi router entry: a pun name, a breakup-lyric password, cliffhanger deaths."""

import os

ENTRY = "I die every night at the cliffhanger because you named me 'Pretty Fly for a Wi-Fi', changed my password to a breakup song lyric, and still expect loyalty during movie night."
CAP = 280


def main():
    assert len(ENTRY) <= CAP, f"entry {len(ENTRY)} chars exceeds cap {CAP}"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
