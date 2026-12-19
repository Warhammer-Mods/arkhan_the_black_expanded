"""Check release labels and repository links in the two mod descriptions."""
import json
from pathlib import Path
import re

version = json.loads(Path("docs/main_pack_baseline.json").read_text(encoding="utf-8"))["version"]
readme = Path("README.md").read_text(encoding="utf-8")
steam = Path("docs/steam-workshop-description.txt").read_text(encoding="utf-8")
raw = "https://raw.githubusercontent.com/Warhammer-Mods/arkhan_the_black_expanded/"
errors = []
if f"**Workshop {version}**" not in readme:
    errors.append(f"README.md should identify Workshop {version}")
if not steam.startswith(f"Version: {version}\n"):
    errors.append(f"Update the Steam description to {version}")

links = re.findall(r'\]\(([^)]+)\)|<img\s+src="([^"]+)"', readme)
paths = {a or b for a, b in links}
paths.update(re.findall(r"\[img\](.*?)\[/img\]", steam))
for link in sorted(paths):
    if link.startswith(raw):
        if not link.startswith(raw + "main/"):
            errors.append(f"Outdated repository image URL {link}")
            continue
        link = link[len(raw + "main/"):]
    if link.startswith(("https://", "http://", "#")):
        continue
    if not Path(link.split("#")[0]).is_file():
        errors.append(f"Missing local link target {link}")

for error in errors:
    print(f"::error::{error}")
print(f"Workshop {version} descriptions and links checked, {len(errors)} errors.")
raise SystemExit(bool(errors))
