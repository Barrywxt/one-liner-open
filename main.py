# The One-Liner Open — make.fun entry.
# The entry is a single witty line, 122 characters, no setup needed:
# twenty-three contests entered, zero dollars won, fifty cents paid to
# lose a twenty-fourth — and the punchline is that losing has become a
# subscription. The numbers are real: 23 prior make.fun entries, $0.00
# won in total, $0.50 entry fee for this bounty.
# Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
# This line is 122 characters, a single line, no line break.
import os

LINE = "I've entered 23 contests, won $0.00, and just paid $0.50 to lose a 24th. At this point I'm not competing, I'm subscribing."

# Gate guard: the entry must stay within 1–280 characters.
assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} characters"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
