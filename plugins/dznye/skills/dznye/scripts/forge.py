#!/usr/bin/env python3
"""Roll fresh conditions for one piece. Randomness comes from the operating system, with no seed.

python forge.py --format post [--n 3] [--c 4,5,4,5,5,4,5,6]
"""
import argparse, math, pathlib, re, secrets, sys

R = secrets.SystemRandom()
WORDS = {  # lowest and highest word count
    "quick": (6, 45), "post": (6, 48), "caption": (3, 28), "hook": (30, 55),
    "turn": (20, 110), "script": (70, 230), "long": (150, 600),
}
AXES = "lexis tempo swing precision concreteness edge wit directness".split()
SPARKS = """ladder kettle receipt goalkeeper lighthouse zip ferry onion scaffolding choir elevator compost
passport trampoline fuse barber tide spreadsheet umbrella yeast crane doorbell chessboard gravel lantern
referee suitcase thermostat orchard stapler satellite bakery puddle mechanic violin queue anchor freezer
kite postman tunnel wasp blueprint laundry volcano pawnshop bicycle iceberg microphone splinter carousel
magnet shipyard candle dentist avalanche keyhole tractor mirror bus-stop parachute sourdough lock
beehive airport crutch rehearsal drain compass wardrobe bonfire tailor glacier toolbox lullaby parking-meter
harbor cactus plumbing trophy static moth gearbox market-stall eclipse shoelace bridge jury popcorn quarry
tattoo greenhouse whistle ruler night-shift hinge monsoon ticket fossil waiter rope stadium pickle attic
switchboard feather concrete lifeguard domino pharmacy echo saddle roundabout hammock archive ember radio""".split()


def persona():
    text = (pathlib.Path(__file__).resolve().parent.parent / "persona.md").read_text(encoding="utf-8")
    block = re.search(r"<!-- instincts:start -->(.*?)<!-- instincts:end -->", text, re.S)
    lines = re.findall(r"^- (.+)$", block.group(1), re.M) if block else []
    row = re.search(r"\| Lexis \|[^\n]*\n\|[-| ]+\|\n\|([^\n]+)\|", text)
    target = [float(x) for x in row.group(1).split("|")] if row else [6] * 8
    return lines, target


def lengths(total):
    """Sentence lengths from a freshly invented distribution, so the rhythm has no house shape."""
    middle, spread = R.uniform(3, 20), R.uniform(0.1, 1.1)
    out, left = [], total
    while left > 0:
        n = min(left, max(1, round(R.lognormvariate(math.log(middle), spread))))
        out.append(n)
        left -= n
    R.shuffle(out)
    return out


def place():
    return "leave it out" if R.random() < 0.25 else f"around {R.randint(0, 100)}% of the way through"


def roll(fmt, current):
    lines, target = persona()
    lo, hi = WORDS[fmt]
    total = R.randint(lo, hi)
    loud = R.sample(lines, min(len(lines), R.randint(2, 7)))
    weights = sorted((R.paretovariate(1.1) for _ in loud), reverse=True)
    out = [f"loud today ({len(loud)} of {len(lines)}; the rest still hum):"]
    out += [f"  {w / sum(weights):4.0%}  {line}" for w, line in zip(weights, loud)]
    out.append(f"length: about {total} words")
    if R.random() < 0.2:
        out.append("shape: none given. Invent a form that isn't in the ledger")
    else:
        out.append("breath: " + " ".join(map(str, lengths(total))) + "  (words per sentence, roughly)")
    out.append(f"start: {R.randint(0, 100)}% into the thought (0 = its beginning, 100 = its conclusion)")
    out.append(f"solid fact or mechanism: around {R.randint(0, 100)}% of the way through")
    out.append(f"turn: {place()}")
    out.append(f"ending: {R.randint(0, 100)}% open (0 = shut, 100 = left hanging)")
    out.append(f"heat: {R.randint(0, 100)}% (0 = murmured, 100 = whole room on its feet)")
    out.append("spark: " + " + ".join(R.sample(SPARKS, 2)) + "  (collide with the subject, then usually hide them)")
    if current:
        step = []
        for c, f in zip(current, target):
            goal = min(c + 3, max(c, f))
            step.append(round(min(10, max(0, c + 0.25 * (goal - c) + R.uniform(-0.6, 0.6))), 1))
        out.append("level: " + " ".join(f"{a} {v}" for a, v in zip(AXES, step)))
    return "\n".join(out)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("--format", choices=WORDS, default="turn")
    p.add_argument("--n", type=int, default=3)
    p.add_argument("--c", help="the user's current level: eight numbers, comma separated")
    a = p.parse_args()
    current = [float(x) for x in a.c.split(",")] if a.c else None
    if current and len(current) != 8:
        p.error("--c needs eight numbers")
    print("\n\n".join(f"[{i + 1}]\n{roll(a.format, current)}" for i in range(a.n)))


if __name__ == "__main__":
    main()
