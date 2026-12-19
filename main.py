import os

# Structure: recipient + specific pain as a question (the hook), then a
# peer company as proof with a concrete result and timeframe (the reason
# to open). Five obvious slots, reusable for any recipient or offer.
lines = [
    "Formula: [Name], [specific pain] at [company]? "
    "[Peer company] cut theirs by [number] in [time]",
    "Example: Maya, cart drop-off at Northwind? "
    "Fern cut theirs by 31% in 2 weeks",
]
entry = "\n".join(lines) + "\n"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(entry)

assert 1 <= len(entry) <= 280, len(entry)
assert len(entry.split()) < 40, len(entry.split())
print(entry, end="")
print(f"chars={len(entry)} words={len(entry.split())}")
