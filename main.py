import os

TEXT = "Tomorrow SOL climbs to $65.40 as spot-ETF buyers chase the break above $63.26 and force shorts to cover into thin liquidity."

assert TEXT == TEXT.strip() and 1 <= len(TEXT) <= 160 and not TEXT.endswith("\n")
out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
