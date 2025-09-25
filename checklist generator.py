import yaml
from collections import defaultdict

# Updated body order
BODY_ORDER = ["Kerbal_Space_Center", "Kerbin", "Mun", "Minmus", "Dune", "Eve"]
SITUATION_ORDER = ["Surface: Landed", "Surface: Splashed", "Flying Low", "Flying High", "In Space Low", "In Space High"]

def generate_grouped_entries():
    """Return a nested dict: body → biome → situation → list of activities"""
    with open("bodies.yaml", "r", encoding="utf-8") as f:
        bodies = yaml.safe_load(f)
    with open("situations.yaml", "r", encoding="utf-8") as f:
        situations = yaml.safe_load(f)

    grouped = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))

    for body, body_data in bodies.items():
        has_atmosphere = body_data.get("has_atmosphere", False)
        allow_splashed = body_data.get("allow_splashed", False)
        landed_only = body_data.get("landed_only", False)
        biomes = ["Global"] + body_data.get("biomes", [])

        for biome in biomes:
            for situation, situation_data in situations.items():
                situation_name = situation_data.get("name", situation)
                requires_atmosphere = situation_data.get("requires_atmosphere", False)
                requires_splashed = situation_data.get("requires_splashed", False)

                if requires_atmosphere and not has_atmosphere:
                    continue
                if requires_splashed and not allow_splashed:
                    continue
                if landed_only and not situation == "SurfaceLanded":
                    continue

                activities = situation_data.get("global" if biome == "Global" else "biome", [])
                if not has_atmosphere:
                    activities = [a for a in activities if a != "Atmosphere Analysis"]

                for activity in activities:
                    grouped[body.strip()][biome.strip()][situation_name.strip()].append(activity.strip())

    return grouped


def write_markdown_checklist(grouped, filename="checklist.md"):
    """Write the nested grouped entries as a Markdown checklist, sorting at output time"""
    with open(filename, "w", encoding="utf-8") as f:
        for body in sorted(grouped.keys(), key=lambda b: BODY_ORDER.index(b) if b in BODY_ORDER else 99):
            f.write(f"## {body}\n\n")
            for biome in sorted(grouped[body].keys(), key=lambda bm: (0, "") if bm == "Global" else (1, bm)):
                f.write(f"### {biome}\n\n")
                for situation in sorted(grouped[body][biome].keys(), key=lambda s: SITUATION_ORDER.index(s) if s in SITUATION_ORDER else 99):
                    f.write(f"#### {situation}\n\n")
                    for activity in sorted(grouped[body][biome][situation]):
                        f.write(f"- [ ] {activity}\n")
                    f.write("\n")  # newline after situation


# Usage
grouped_entries = generate_grouped_entries()
write_markdown_checklist(grouped_entries)
