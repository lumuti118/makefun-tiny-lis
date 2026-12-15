import os
from bisect import bisect_left
from pathlib import Path
in_dir = Path(os.getenv("MAKEFUN_INPUT_DIR", "/input"))
out_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
in_path = next(in_dir.glob("*.in"))
values = iter(map(int, in_path.read_text().split()))
lines = []
for _ in range(next(values)):
    ends = []
    for _ in range(next(values)):
        item = next(values)
        slot = bisect_left(ends, item)
        if slot == len(ends):
            ends.append(item)
        else:
            ends[slot] = item
    lines.append(str(len(ends)))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / (in_path.stem + ".out")
out_path.write_text("\n".join(lines) + "\n")
