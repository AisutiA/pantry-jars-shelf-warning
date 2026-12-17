"""Write the pantry-jars grandma entry to the required text path."""

from pathlib import Path

line = "Grandma, I sort a company's numbers like pantry jars, then warn them which shelf is about to fall."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line, encoding="utf-8")
