JOKE = "My bank app congratulated me for saving money, which is how I learned my card had been declined at lunch."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(JOKE)
