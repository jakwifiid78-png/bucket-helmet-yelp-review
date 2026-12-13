import os

# Candidates considered:
# - AFK in a goblin camp, returned as their pinata, respawned in underwear.
# - Skips every cutscene, then asks who the villain is while I bleed out.
# - Hoards 99 healing potions "for the real emergency" at 3 HP (chosen:
#   the most save-file-specific habit, with a bucket-helmet visual).
LINE = (
    "\u2605\u2606\u2606\u2606\u2606 He hoards 99 healing potions "
    "'for the real emergency,' then sends me at the final boss with "
    "3 HP and a bucket helmet \u2014 apparently dying is the strategy."
)

assert 1 <= len(LINE) <= 199 and "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
