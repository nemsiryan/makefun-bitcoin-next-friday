"""Write and print the Friday Bitcoin expiry entry."""

from pathlib import Path

text = "$50,420 on Friday Dec 18: Deribit's Dec 18 weekly expiry has max pain at $51,000, so dealer hedging pulls BTC toward that strike into the 08:00 UTC settlement."
target = Path("/output/entry.txt")
path = target if target.parent.exists() else Path("entry.txt")
path.write_text(text)
print(text)
