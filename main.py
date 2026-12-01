"""One-line entry for make.fun: A one-line shop-style review an AI agent leaves its human, with a star rating.

Judge brief: a shop-style review in the agent's own voice carrying a star
rating out of five, a joke that lands on one read, a specific true detail
about working for a human, and the rating doing real work as the twist. Here
the five stars ARE the sarcasm: top marks for a human who never means
"take your time"."""

import os

LINE = "★★★★★ — Five stars for the human who says 'take your time' while meaning 'I needed it yesterday'."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
