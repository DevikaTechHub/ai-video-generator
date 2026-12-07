def detect_characters(story: str):
    story_lower = story.lower()

    # Check specific descriptions first.
    # This prevents "young scientist" + "scientist"
    # from becoming two separate characters.
    if "young scientist" in story_lower:
        return ["Young Scientist"]

    if "scientist" in story_lower:
        return ["Scientist"]

    character_rules = [
        ("young woman", "Young Woman"),
        ("young man", "Young Man"),
        ("student", "Student"),
        ("detective", "Detective"),
        ("doctor", "Doctor"),
        ("teacher", "Teacher"),
        ("explorer", "Explorer"),
        ("traveler", "Traveler"),
        ("artist", "Artist"),
        ("princess", "Princess"),
        ("soldier", "Soldier"),
        ("woman", "Woman"),
        ("man", "Man"),
        ("girl", "Girl"),
        ("boy", "Boy"),
    ]

    for keyword, character in character_rules:
        if keyword in story_lower:
            return [character]

    return ["Main Character"]


def detect_locations(story: str):
    story_lower = story.lower()

    locations = []

    location_rules = [
        ("underwater city", "Hidden Underwater City"),
        ("underwater", "Deep Ocean"),
        ("storm", "Stormy Ocean"),
        ("ocean", "Open Ocean"),
        ("sea", "Open Sea"),
        ("forest", "Mysterious Forest"),
        ("mountain", "Mountain Region"),
        ("desert", "Desert"),
        ("village", "Village"),
        ("school", "School"),
        ("hospital", "Hospital"),
        ("laboratory", "Research Laboratory"),
        ("lab", "Research Laboratory"),
        ("castle", "Ancient Castle"),
        ("island", "Remote Island"),
        ("lighthouse", "Lighthouse"),
        ("city", "City"),
    ]

    for keyword, location in location_rules:
        if keyword in story_lower:
            if location not in locations:
                locations.append(location)

    return locations or ["Story Environment"]


def create_scene(
    number,
    title,
    location,
    characters,
    duration,
    description,
    visual_prompt,
    dialogue="",
):
    return {
        "scene_number": number,
        "title": title,
        "location": location,
        "characters": characters,
        "duration": duration,
        "description": description,
        "dialogue": dialogue,
        "visual_prompt": visual_prompt,
    }


def generate_storyboard(story: str):

    story = story.strip()

    characters = detect_characters(story)
    locations = detect_locations(story)

    main_character = characters[0]
    story_lower = story.lower()

    # --------------------------------------------------
    # TITLE DETECTION
    # --------------------------------------------------

    if "underwater city" in story_lower:
        title = "The Hidden City"

    elif "forest" in story_lower:
        title = "The Mystery of the Forest"

    elif "lighthouse" in story_lower:
        title = "The Lighthouse Secret"

    elif "storm" in story_lower:
        title = "Before the Storm"

    else:
        title = "A New Story"

    # --------------------------------------------------
    # UNDERWATER STORY
    # --------------------------------------------------

    if (
        "underwater" in story_lower
        or "ocean" in story_lower
        or "sea" in story_lower
    ):

        scenes = [

            create_scene(
                1,
                "The Descent",
                "Deep Ocean",
                characters,
                7,
                (
                    f"{main_character} descends deep beneath "
                    "the ocean and discovers something unusual "
                    "hidden below the surface."
                ),
                (
                    f"Cinematic underwater exploration scene "
                    f"featuring {main_character}. "
                    "Deep blue ocean, beams of sunlight "
                    "passing through the water, mysterious "
                    "ancient structures in the distance, "
                    "realistic underwater particles, "
                    "cinematic lighting, highly detailed "
                    "professional film still."
                ),
            ),

            create_scene(
                2,
                "The Hidden City",
                "Hidden Underwater City",
                characters,
                8,
                (
                    f"{main_character} discovers a vast hidden "
                    "underwater city filled with ancient "
                    "architecture and mysterious technology."
                ),
                (
                    f"Epic cinematic reveal of a hidden "
                    f"underwater city discovered by "
                    f"{main_character}. "
                    "Massive ancient underwater buildings, "
                    "glowing structures, schools of fish, "
                    "deep ocean atmosphere, volumetric light, "
                    "photorealistic cinematic composition."
                ),
            ),

            create_scene(
                3,
                "The Approaching Storm",
                "Stormy Ocean",
                characters,
                8,
                (
                    "A powerful storm approaches the ocean "
                    "and threatens to destroy the hidden city."
                ),
                (
                    f"Dramatic cinematic underwater storm scene. "
                    f"{main_character} watches the approaching "
                    "storm from the hidden city. "
                    "Dark ocean clouds above, powerful waves, "
                    "underwater structures shaking, dramatic "
                    "lighting, intense atmosphere, "
                    "high-end science fiction film still."
                ),
            ),

            create_scene(
                4,
                "The Rescue",
                "Hidden Underwater City",
                characters,
                9,
                (
                    f"{main_character} races through the "
                    "underwater city and discovers a way "
                    "to protect it from the storm."
                ),
                (
                    f"Heroic cinematic rescue sequence featuring "
                    f"{main_character} inside the hidden underwater "
                    "city. Ancient technology activates around "
                    "the character, dramatic blue lighting, "
                    "floating particles, intense action, "
                    "realistic cinematic photography."
                ),
            ),

            create_scene(
                5,
                "A New Beginning",
                "Hidden Underwater City",
                characters,
                7,
                (
                    "The storm passes and the hidden city "
                    "survives. The discovery changes "
                    "the future of humanity."
                ),
                (
                    f"Beautiful emotional ending featuring "
                    f"{main_character} overlooking the surviving "
                    "underwater city. Calm ocean, glowing "
                    "architecture, peaceful atmosphere, "
                    "soft cinematic lighting, wide establishing "
                    "shot, professional movie still."
                ),
            ),
        ]

    # --------------------------------------------------
    # FOREST STORY
    # --------------------------------------------------

    elif "forest" in story_lower:

        scenes = [

            create_scene(
                1,
                "Into the Forest",
                "Mysterious Forest",
                characters,
                7,
                (
                    f"{main_character} enters a mysterious "
                    "forest searching for answers."
                ),
                (
                    f"Cinematic forest scene featuring "
                    f"{main_character}. Ancient trees, "
                    "soft sunlight through leaves, mist, "
                    "mysterious atmosphere, realistic "
                    "cinematic photography."
                ),
            ),

            create_scene(
                2,
                "The Discovery",
                "Mysterious Forest",
                characters,
                8,
                (
                    f"{main_character} discovers a hidden "
                    "secret deep inside the forest."
                ),
                (
                    f"Mysterious cinematic discovery featuring "
                    f"{main_character}. Hidden ancient object "
                    "among enormous trees, atmospheric mist, "
                    "dramatic lighting, highly detailed "
                    "film still."
                ),
            ),

            create_scene(
                3,
                "The Threat",
                "Mysterious Forest",
                characters,
                8,
                (
                    "A dangerous force appears and "
                    "changes everything."
                ),
                (
                    f"Dark cinematic forest confrontation "
                    f"featuring {main_character}. "
                    "Heavy mist, dramatic shadows, "
                    "intense atmosphere, realistic lighting, "
                    "cinematic composition."
                ),
            ),

            create_scene(
                4,
                "The Choice",
                "Mysterious Forest",
                characters,
                8,
                (
                    f"{main_character} must make a difficult "
                    "decision to protect the forest."
                ),
                (
                    f"Emotional cinematic moment featuring "
                    f"{main_character} making a difficult "
                    "decision in the forest. Dramatic "
                    "lighting, expressive character acting, "
                    "cinematic close-up."
                ),
            ),

            create_scene(
                5,
                "The New Dawn",
                "Mysterious Forest",
                characters,
                7,
                (
                    "The conflict ends and the forest "
                    "returns to peace."
                ),
                (
                    f"Beautiful cinematic ending featuring "
                    f"{main_character} in a peaceful forest "
                    "at sunrise. Golden light, mist, "
                    "natural environment, emotional "
                    "cinematic photography."
                ),
            ),
        ]

    # --------------------------------------------------
    # GENERIC STORY
    # --------------------------------------------------

    else:

        scenes = [

            create_scene(
                1,
                "The Beginning",
                locations[0],
                characters,
                7,
                (
                    f"Introduce {main_character} and establish "
                    "the world and situation of the story."
                ),
                (
                    f"Cinematic opening scene based on: {story}. "
                    f"Show {main_character} in the story environment. "
                    "Wide cinematic composition, realistic lighting, "
                    "atmospheric depth, professional film still."
                ),
            ),

            create_scene(
                2,
                "The Discovery",
                locations[0],
                characters,
                8,
                (
                    f"{main_character} discovers something "
                    "important that changes the story."
                ),
                (
                    f"Cinematic discovery scene based on: {story}. "
                    f"Show {main_character} experiencing an important "
                    "discovery. Dramatic lighting, realistic details, "
                    "cinematic composition."
                ),
            ),

            create_scene(
                3,
                "The Conflict",
                locations[0],
                characters,
                8,
                (
                    f"A major conflict appears and "
                    f"{main_character} must face the challenge."
                ),
                (
                    f"Cinematic conflict scene based on: {story}. "
                    f"Show {main_character} facing the central "
                    "challenge. Dramatic atmosphere, realistic "
                    "characters, dynamic camera composition."
                ),
            ),

            create_scene(
                4,
                "The Turning Point",
                locations[0],
                characters,
                8,
                (
                    f"{main_character} makes an important decision "
                    "that changes the outcome."
                ),
                (
                    f"Emotional cinematic turning point based on: "
                    f"{story}. Show {main_character} making an "
                    "important decision. Expressive acting, "
                    "dramatic lighting, cinematic framing."
                ),
            ),

            create_scene(
                5,
                "The Resolution",
                locations[0],
                characters,
                7,
                (
                    "The central conflict is resolved and "
                    "the story reaches its conclusion."
                ),
                (
                    f"Cinematic final scene based on: {story}. "
                    f"Show {main_character} after the conflict "
                    "has been resolved. Emotional atmosphere, "
                    "beautiful environment, soft cinematic "
                    "lighting, professional movie still."
                ),
            ),
        ]

    return {
        "title": title,

        "logline": (
            f"{main_character} embarks on a cinematic journey "
            "filled with discovery, danger, and a decisive "
            "moment that changes everything."
        ),

        "characters": [
            {
                "name": character,
                "description": (
                    f"{character} is the main character of the story. "
                    "Their appearance, clothing, personality, "
                    "and visual identity should remain consistent "
                    "across all scenes."
                ),
            }
            for character in characters
        ],

        "locations": locations,

        "scenes": scenes,
    }