"""One Instant Noodle Pack, One Genius Upgrade -- make.fun entry.

Writes a single plain-text sentence (max 180 characters) to
/output/entry.txt: the one upgrade that turns a packet of instant
noodles into a restaurant-grade bowl. Stdlib only.
"""

from pathlib import Path

LINE = "Serve the noodles in a sesame-oiled hot bowl with scallions and crisp shallots, the soft egg placed beside them \u2014 never on top \u2014 so the eater cracks it open."

MAX_CHARS = 180


def main():
    if len(LINE) > MAX_CHARS:
        raise ValueError("line is %d chars, over the %d limit" % (len(LINE), MAX_CHARS))
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("line must be exactly one sentence")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    if out.read_text(encoding="utf-8") != LINE:
        raise ValueError("read-back mismatch on %s" % out)
    print("wrote %d chars to %s" % (len(LINE), out))


if __name__ == "__main__":
    main()
