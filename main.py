"""Write and print the Bitcoin expiry entry text."""

from pathlib import Path

text = "$44,180 on Friday Dec 18: the Dec 18 quarterly Deribit expiry pins price to max pain near $44k as dealers hedge into the 08:00 UTC settlement."
output_path = Path("/output/entry.txt")

try:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text)
except OSError:
    Path("entry.txt").write_text(text)

print(text)
