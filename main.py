JOKE = "My bank app congratulated me for saving money, which is how I learned my card had been declined at lunch."

from pathlib import Path

Path("/output/entry.txt").write_bytes(JOKE.encode("utf-8"))
