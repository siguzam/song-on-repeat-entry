from pathlib import Path
import os
import shutil


entry_path = Path(__file__).with_name("entry.txt")
entry = entry_path.read_text(encoding="utf-8")
content = entry.rstrip("\n")
length = len(content)
assert 1 <= length <= 200, f"entry length must be 1..200 characters, got {length}"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(entry_path, output_dir / "entry.txt")
print(length)
