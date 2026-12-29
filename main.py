"""Keys locked themselves inside: one-sentence excuse."""

import os

ENTRY = "I locked myself inside at 7:12, clicked the deadbolt at 7:13, and watched through the peephole while Dina carried your interview shoes to the lobby and introduced you as locked-out."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
