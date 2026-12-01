"""The funniest excuse for skipping the gym today.
The gym DJ kept playing the same song on loop, and that felt
less like a playlist and more like the universe telling me to leave.
"""

import os

# Third time the same song played, the universe was clearly talking to me.
ENTRY = "The gym DJ played the same song on loop for the third time — clearly a sign from the universe, so I went home."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
