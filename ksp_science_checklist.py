# KSP Science Checklist Markdown Generator

# Experiments per situation (from the wiki table)

science_mapping = {
    "Surface: Landed": {
        "Global": ["EVA Experiments"],
        "Biome": [
            "Surface Sample", "EVA Report", "Asteroid Sample", "Comet Sample",
            "Crew Report", "Mystery Goo Observation", "Materials Study",
            "Temperature Scan", "Atmospheric Pressure Scan", "Gravity Scan",
            "Seismic Scan", "Atmosphere Analysis"
        ]
    },
    "Surface: Splashed": {
        "Biome": [
            "Surface Sample", "EVA Report", "Asteroid Sample", "Comet Sample",
            "Crew Report", "Mystery Goo Observation", "Materials Study",
            "Temperature Scan", "Atmospheric Pressure Scan", "Gravity Scan"
        ]
    },
    "Flying Low": {
        "Global": ["Mystery Goo Observation", "Materials Study", "Atmospheric Pressure Scan"],
        "Biome": [
            "EVA Report", "Asteroid Sample", "Comet Sample",
            "Crew Report", "Temperature Scan", "Atmosphere Analysis"
        ]
    },
    "Flying High": {
        "Global": [
            "EVA Report", "Asteroid Sample", "Comet Sample", "Crew Report",
            "Mystery Goo Observation", "Materials Study", "Temperature Scan",
            "Atmospheric Pressure Scan"
        ],
        "Biome": ["Atmosphere Analysis"]
    },
    "In Space Low": {
        "Global": [
            "EVA Experiments", "Asteroid Sample", "Comet Sample", "Crew Report",
            "Mystery Goo Observation", "Materials Study", "Temperature Scan",
            "Atmospheric Pressure Scan", "Magnetometer Boom"
        ],
        "Biome": ["EVA Report", "Gravity Scan"]
    },
    "In Space High": {
        "Global": [
            "EVA Report", "EVA Experiments", "Asteroid Sample", "Comet Sample",
            "Crew Report", "Mystery Goo Observation", "Materials Study",
            "Temperature Scan", "Atmospheric Pressure Scan", "Infrared Telescope",
            "Magnetometer Boom"
        ],
        "Biome": ["Gravity Scan"]
    }
}

# Celestial bodies and their biomes (simplified — extend as needed)
bodies = {
    "Kerbin": {"biomes": [
        "Ice Caps", "Northern Ice Shelf", "Southern Ice Shelf", "Tundra",
        "Highlands", "Mountains", "Grasslands", "Deserts", "Badlands",
        "Shores", "Water"
    ], "has_atmosphere": True},
    "Mun": {"biomes": [
        "Poles", "Polar Lowlands", "Highlands", "Midlands", "Lowlands",
        "Midland Craters", "Highland Craters", "Canyons", "East Farside Crater",
        "Farside Crater", "Polar Crater", "Southwest Crater", "Northwest Crater",
        "East Crater", "Twin Craters", "Farside Basin", "Northeast Basin"
    ], "has_atmosphere": False},
    "Minmus": {"biomes": [
        "Poles", "Lowlands", "Midlands", "Highlands", "Slopes",
        "Flats", "Lesser Flats", "Great Flats", "Greater Flats"
    ], "has_atmosphere": False},
    "Duna": {"biomes": [
        "Poles", "Polar Highlands", "Polar Craters", "Highlands", "Midlands",
        "Lowlands", "Craters", "Midland Sea", "Northeast Basin", "Southern Basin",
        "Northern Shelf", "Midland Canyon", "Eastern Canyon", "Western Canyon"
    ], "has_atmosphere": True},
    "Eve": {"biomes": [
        "Poles", "Lowlands", "Midlands", "Highlands", "Foothills", "Peaks",
        "Impact Ejecta", "Craters (Inaccesible)", "Explodium Sea", "Akatsuki Lake",
        "Shallows", "Crater Lake", "Western Sea", "Olympus", "Eastern Sea"
    ], "has_atmosphere": True},
    "Kerbal Space Center": {"biomes": [
    "Baikerbanur", "Baikerbanur LaunchPad", "Island Airfield", "Woomerang Launch Site",
    "KSC", "Administration", "Astronaut Complex", "Crawlerway", "Flag Pole",
    "LaunchPad", "Mission Control", 
    "R&D Central Building", "R&D Corner Lab", "R&D Main Building", "R&D Observatory",
    "R&D Side Lab", "R&D Small Lab", "R&D Tanks", "R&D Wind Tunnel", 
    "Runway", "SPH Main Building", "SPH Round Tank", "SPH Tanks", "SPH Water Tower",
    "Tracking Station Dish East", "Tracking Station Dish North", "Tracking Station Dish South",
    "Tracking Station Hub", 
    "VAB Main Building", "VAB Pod Memorial", "VAB Round Tank", "VAB Tanks"
], "has_atmosphere": True}
}


def generate_checklist(filename):
    splashable_bodies = {"Kerbin", "Eve", "Laythe"}  # bodies that can have splashed experiments

    with open(filename, "w", encoding="utf-8") as f:
        for body_name, body_data in bodies.items():
            f.write(f"# {body_name}\n\n")
            has_atmosphere = body_data["has_atmosphere"]

            # Combine Global + biomes
            for biome in ["Global"] + body_data["biomes"]:
                f.write(f"## {biome}\n\n")

                for situation, scopes in science_mapping.items():
                    # Skip Flying situations if no atmosphere
                    if not has_atmosphere and situation in ["Flying Low", "Flying High"]:
                        continue

                    # KSC cannot do space or splashed
                    if body_name == "Kerbal Space Center" and situation in ["In Space Low", "In Space High", "Surface: Splashed"]:
                        continue

                    # Skip splashed on non-water bodies
                    if situation == "Surface: Splashed" and body_name not in splashable_bodies:
                        continue

                    # Collect experiments for this scope
                    experiments = []
                    if biome == "Global" and "Global" in scopes:
                        experiments = scopes["Global"]
                    elif biome != "Global" and "Biome" in scopes:
                        experiments = scopes["Biome"]

                    # Skip atmosphere-related experiments if no atmosphere
                    experiments = [exp for exp in experiments if has_atmosphere or exp != "Atmosphere Analysis"]

                    if experiments:
                        f.write(f"### {situation}\n")
                        for exp in experiments:
                            f.write(f"- [ ] {exp}\n")
                        f.write("\n")
                f.write("\n")




if __name__ == "__main__":
    filename = "ksp_science_checklist.md"
    generate_checklist(filename)
    print(f"✅ Checklist generated: {filename}")
