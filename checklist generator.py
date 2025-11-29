import yaml
from collections import defaultdict

# Updated body order
BODY_ORDER = [
    "Kerbal_Space_Center",
    "Kerbin",
    "Mun",
    "Minmus",
    "Duna",
    "Ike",
    "Eve",
    "Gilly",
    "Dres",
    "Jool",
    "Laythe",
    "Vall",
    "Tylo",
    "Bop",
    "Pol",
    "Eeloo",
    "Moho",
    "Kerbol"
]
SITUATION_ORDER = ["Surface: Landed", "Surface: Splashed", "Flying Low", "Flying High", "In Space Low", "In Space High"]

def generate_grouped_entries():
    """Return a nested dict: body → biome → situation → list of activities"""
    with open("bodies.yaml", "r", encoding="utf-8") as f:
        bodies = yaml.safe_load(f)
    with open("situations.yaml", "r", encoding="utf-8") as f:
        situations = yaml.safe_load(f)

    grouped = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))

    for body, body_data in bodies.items():
        allowed_situations = body_data.get("allowed_situations", [])
        biomes = ["Global"] + body_data.get("biomes", [])

        for biome in biomes:
            for situation, situation_data in situations.items():
                situation_name = situation_data.get("name", situation)

                if situation not in allowed_situations:
                    continue

                activities = situation_data.get("global" if biome == "Global" else "biome", [])

                if "Atmosphere Analysis" in activities and ("FlyingLow" not in allowed_situations and "FlyingHigh" not in allowed_situations):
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

    print(f"Checklist written to {filename}")


def write_summary(grouped, situations_file="situations.yaml", filename="summary.md"):
    """Write a summary table per body showing total global + biome activities per situation."""
    import yaml

    # Load situations.yaml for activity counts
    with open(situations_file, "r", encoding="utf-8") as f:
        situations_data = yaml.safe_load(f)

    with open(filename, "w", encoding="utf-8") as f:
        total_bodies = len(grouped)
        f.write(f"# KSP Science Checklist Summary\n\n")
        f.write(f"**Total bodies:** {total_bodies}\n\n")

        f.write("## Totals per body\n\n")
        f.write("| Body | Total Biomes | Global Situations | Biome Situations |\n")
        f.write("|------|-------------|-----------------|----------------|\n")

        for body in sorted(grouped.keys(), key=lambda b: BODY_ORDER.index(b) if b in BODY_ORDER else 99):
            biomes = grouped[body]

            # Count all biomes except Global
            total_biomes = len([b for b in biomes.keys() if b != "Global"])
            # Total situations
            total_global_situations = len(biomes.get("Global", {}))
            biome_situations = {k: v for k, v in biomes.items() if k != "Global"}
            total_biome_situations = len(next(iter(biome_situations.values()))) if biome_situations else 0

            f.write(f"| {body} | {total_biomes} | {total_global_situations} | {total_biome_situations} |\n")

        f.write("\n## Detailed Table\n\n")
        f.write("| Body | Situation | Total Activities | Global Activities | Biome Activities |\n")
        f.write("|------|-----------|-----------------|-----------------|----------------|\n")

        for body in sorted(grouped.keys(), key=lambda b: BODY_ORDER.index(b) if b in BODY_ORDER else 99):
            biomes = grouped[body]

            # Global + Biome counts per situation
            global_situations = biomes.get("Global", {})
            # Take first biome as representative
            first_biome_activities = None
            for b in biomes:
                if b != "Global":
                    first_biome_activities = biomes[b]
                    break

            for situation in sorted(global_situations.keys(), key=lambda s: SITUATION_ORDER.index(s) if s in SITUATION_ORDER else 99):
                global_count = len(global_situations[situation])
                biome_count = len(first_biome_activities[situation]) if first_biome_activities else 0
                total_count = global_count + biome_count

                f.write(
                    f"| {body} | {situation} | {total_count} | {global_count} | {biome_count} |\n"
                )

    print(f"Summary written to {filename}")



# Usage
grouped_entries = generate_grouped_entries()
write_markdown_checklist(grouped_entries)
write_summary(grouped_entries)
