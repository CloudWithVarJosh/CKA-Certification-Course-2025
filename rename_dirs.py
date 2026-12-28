from pathlib import Path
import re

DRY_RUN = False

for folder in Path(".").iterdir():
    if not folder.is_dir() or not re.fullmatch(r"Day \d+", folder.name):
        continue

    readme = next(
        (f for f in folder.iterdir()
         if f.name.lower() == "readme.md"),
        None
    )

    if not readme:
        continue

    with readme.open(encoding="utf-8-sig") as file:
        title = file.readline().strip()

    # Extract day number
    day = int(folder.name.split()[-1])

    # Remove unnecessary text
    title = re.sub(r"^#+\s*Day\s+\d+\s*:\s*", "", title)
    title = title.split("|")[0].strip()

    # Remove invalid filename characters
    title = re.sub(r'[<>:"/\\|?*]', "-", title)

    new_name = f"Day {day:02d}-{title}"
    destination = folder.with_name(new_name)

    if destination.exists():
        print(f"Skipped: {destination} already exists")
        continue

    print(f"{folder.name} --> {new_name}")

    if not DRY_RUN:
        folder.rename(destination)