"""Grounded fragment pools for The Butterfly Effect narrative engine.

These pools are intentionally narrow. Each entry supports a concrete scene fact:
NPC memory, faction pressure, location changes, identity callbacks, or delayed
consequence. Broad sensory/metaphor fragments were removed because they allowed
the engine to decorate scenes with unsupported nouns.
"""

ENV_VARS = {
    "surface": [
        "stone",
        "wood",
        "iron",
        "mud",
        "road dust",
        "oilcloth",
        "granite",
        "salt",
        "ash",
        "old paper",
    ],
}

NPC_TICS = [
    "they touch the signet at their throat before answering",
    "they count your exits with one slow movement of the eyes",
    "they rub old ink from the side of their thumb",
    "they pause whenever your pack shifts, listening for metal",
    "they keep their wounded side angled away from you",
    "they fold every sentence as carefully as a letter",
    "they check the road behind you before meeting your gaze",
    "they press two fingers against a hidden charm under the coat",
    "they speak only after the rain has filled the silence",
    "they hold still in the practiced way of someone avoiding notice",
    "they smile too late, as if remembering the shape of courtesy",
    "they watch your hands instead of your face",
    "they move their jaw around a name they will not say",
    "they tap a route-map rhythm against their sleeve",
    "they breathe through pain and pretend it is patience",
    "they keep their fingers poised above their coin purse",
    "they trace a circle in the dust each time you mention the Glass Abbey",
    "they clear their throat before pronouncing any proper nouns",
    "they shift their stance to conceal the faded emblem on their chest",
    "they glance upward at the sky as if estimating how much time remains",
    "they look at your boots, measuring the miles you have walked",
    "they adjust the collar of their heavy cloak, hiding a scar",
    "they blink slowly, like an owl adapting to a sudden light",
]

NPC_ARCHETYPES = [
    "border scout",
    "debt clerk",
    "pilgrim courier",
    "failed officer",
    "salt broker",
    "road surgeon",
    "abbey informant",
    "map thief",
    "gravewarden witness",
    "runaway heir",
    "muted negotiator",
    "cart road saboteur",
    "black ford guide",
    "ledger priest",
]

NPC_SECRETS = [
    "they sold a route that should have stayed unwritten",
    "they know which faction burned the toll records",
    "they are carrying a message addressed to your old name",
    "they watched a patrol vanish and reported the wrong direction",
    "they have been paid twice to betray the same traveler",
    "they hid a survivor where the official count says none remained",
    "they can identify the mark that keeps appearing near your path",
    "they owe protection to someone who wants you delayed",
    "they remember your role from a version of the story you deny",
    "they buried a key under a milestone and no longer know why",
    "they are a spy posing as a simple pilgrim to track the red-cloaked soldiers",
    "they poisoned the well at the crossroad to halt the faction's advance",
    "they carry the signet ring of a deceased high officer in their shoe",
    "they know the secret password that opens the gates of the iron fort",
    "they witnessed the murder of the cartographer but kept silent to save their sister",
    "they are the one who sent the anonymous message warning you",
    "they stole the map you are using from the archives of the Toll Guild",
    "they have a price on their head in three separate provinces",
]

NPC_WANTS = [
    "to leave the region before the weather closes the road",
    "to trade information without becoming its owner",
    "to make you choose a side where neutrality used to be possible",
    "to recover a ledger before the names inside it start dying",
    "to buy one clean hour for someone they failed",
    "to learn whether your reputation is useful or fatal",
    "to pass a warning to the Glass Abbey without being seen",
    "to have their betrayal understood as necessity",
    "to test whether you are the kind of person rumours claim",
    "to move a hidden witness from one danger into another",
    "to find a guide who can lead them safely through the whispering woods",
    "to destroy the letter they are carrying before it falls into the wrong hands",
    "to negotiate a truce between the local villagers and the guards",
    "to steal your journal while you sleep to copy the routes you have mapped",
    "to locate the grave of their mentor to pay a final debt",
    "to get a warm meal and a dry place to rest before the scouts return",
    "to exchange their heavy broadsword for a fast horse",
    "to convince you that their faction is the lesser of the two evils",
]

NPC_LOYALTIES = [
    "soldiers in red",
    "the Toll Guild",
    "the Glass Abbey",
    "moth-cloaked pilgrims",
    "gravewardens",
    "salt smugglers",
    "exiled banner-men",
    "keepers of the old road",
    "the Hollow Court",
    "the Cartographers Accord",
    "black border scouts",
    "border healers",
]

NPC_MEMORY_REACTIONS = {
    "ally": [
        "Their guarded face softens by one careful degree; they remember what you risked.",
        "They leave space beside the fire without offering it aloud.",
        "They answer the question you are too proud to ask first.",
    ],
    "neutral": [
        "They measure you against what the road has been saying.",
        "They keep courtesy between you like a knife laid flat.",
        "They remember enough to be cautious, not enough to be kind.",
    ],
    "hostile": [
        "The look they give you has already made its decision.",
        "They use your name like evidence.",
        "Nothing in their posture offers a road back to trust.",
    ],
}

NPC_DIALOGUE = [
    '"You have been described badly; I am deciding whether badly means accurately."',
    '"Names move faster than feet here. Yours arrived wet, cold, and armed."',
    '"If you want truth, pay in something heavier than coin."',
    '"No one crosses this stretch without owing a future favor."',
    '"The road has started making room for you. That should frighten you."',
    '"I can tell you who saw it. I cannot promise they are still alive."',
    '"Speak carefully. Half the roofs here repeat what they hear."',
    '"I know what you did two villages back. I know who survived it."',
    '"There is a version of this story where you turn around. I recommend it."',
    '"You carry old weather with you. People notice."',
    '"Ask the right question and I will risk a useful answer."',
    '"Do not mistake silence for ignorance. We keep accounts."',
]

PIVOT_BEATS = [
    "By sunset, {faction} has barred the road behind {location}; return will now cost more than courage.",
    "{npc} changes allegiance in the space between one breath and the next, and {region} quietly changes with them.",
    "A witness repeats what you did earlier, but the rumour has grown teeth by the time it reaches {region}.",
    "The old path near {location} is gone, swallowed by weather, sabotage, or a decision made without you.",
    "Someone spends your name as currency, and {faction} accepts it at a ruinous rate.",
    "A local account in {region} adds one unpaid line pointing back to {wound}.",
    "The faction banners at {location} are rehung before dawn, and nobody admits who ordered it.",
    "An ally near {location} pays for helping you, which means the help has become part of the world's debt.",
    "{faction} hears of the {item} at {location} and starts treating it as proof.",
    "The weather turns around {location} as if the road itself has chosen a side.",
]

AMBIENT_EVENTS = {
    "road": [
        "A cart passes with its wheels wrapped in cloth, hiding either cargo or grief.",
        "Someone has corrected the mile marker by knife, then corrected the correction.",
        "The ditch holds fresh bootprints facing both directions and belonging to no visible traveler.",
        "A toll notice has been nailed over a prayer, and both are still wet.",
    ],
    "settlement": [
        "Market voices lower as you pass, then rise behind you in a different arrangement.",
        "A child is pulled indoors before they can finish pointing at your gear.",
        "Someone has left bread on a windowsill with a black thread tied through it.",
        "The inn sign has been turned inward, as if hospitality has become a private matter.",
    ],
    "ruin": [
        "Old ash shifts in a wind that does not reach your face.",
        "A carved name has been recently scratched out with professional patience.",
        "Water collects in the stone sockets of statues whose eyes were removed long ago.",
        "Someone has swept one path clean through the dust, then vanished from it.",
    ],
    "wilderness": [
        "Birdsong stops in sections, as though the trees pass warning by border.",
        "The mud preserves a running track that begins without approach.",
        "A snare hangs open, bait untouched, trigger already sprung.",
        "Rainwater gathers in hoofprints too large for any local horse.",
    ],
    "interior": [
        "A latch clicks somewhere in the walls and then regrets the sound.",
        "The hearth is cold, but ash has been stirred within the hour.",
        "A ledger page curls near the flame without burning.",
        "Dust has been cleared from one chair and no others.",
    ],
}

# Genre-specific ambient events so sci-fi, feline, and noir scenes never leak medieval imagery.
GENRE_AMBIENT_EVENTS = {
    "scifi": [
        "A loose tether clicks softly against the hull plating before settling in microgravity.",
        "Telemetry static spikes across an unused channel, then drops flat.",
        "Frost crystals shear off an external conduit in a silent pale drift.",
        "A maintenance drone blinks amber in the far sector, tracking nothing visible.",
        "Hull metal ticks as shadows lengthen across the sunward bulkhead.",
    ],
    "cyberpunk": [
        "A flickering holo-billboard stalls mid-frame, washing the damp concrete in magenta static.",
        "Cooling vents exhale warm ozone into the narrow alley below.",
        "A courier drone threads between power cables overhead, its optic sweep pausing briefly.",
        "Somewhere beneath the grate, a transformer hums out of sync with the grid.",
    ],
    "feline": [
        "A shutter slams two stories up, scattering startled sparrows across the eaves.",
        "Rain drips steadily from a rusted gutter into an overturned tin.",
        "A distant kitchen window opens, releasing a warm draft of bread and roasting fat.",
        "Something small skitters behind a loose brick, then freezes dead still.",
        "The scent of another stray lingers sharp along the wet base of the drainpipe.",
    ],
    "mystery": [
        "A cab hisses past on wet asphalt, its tail-lights smearing red across the puddles.",
        "Steam curls from a street grate and swallows the lower half of the alley lamp.",
        "A blind slats shut in an upper window a moment after you look up.",
        "The payphone booth at the corner buzzes with a dead line nobody hung up.",
        "Rainwater runs dark around a discarded newspaper folded open to the obituaries.",
    ],
    "horror": [
        "A floorboard settles behind you with the measured weight of a careful footstep.",
        "Water ticks from the ceiling in a rhythm that slows whenever you stop moving.",
        "The air drops several degrees without a draft to explain it.",
        "A portrait frame hangs slightly crooked, its dust undisturbed beneath the edge.",
    ],
    "adventure": [
        "Wind shifts through the canopy, carrying the metallic scent of coming rain.",
        "Loose scree rattles down a nearby slope and vanishes into the shadows.",
        "A faded trail cairn stands freshly rebuilt, stones balanced too neatly for chance.",
        "Insects fall abruptly quiet along the narrow stretch ahead.",
    ],
}

GENRE_ITEMS = {
    "scifi": {
        "weapon": [("Plasma Cutter", "cuts jammed hull seals in a pinch"), ("Arc Baton", "delivers a short disabling shock")],
        "armour": [("Kevlar Patch Kit", "reinforces a torn suit seam"), ("Thermal Liner", "blunts the deep orbital cold")],
        "consumable": [("O2 Reserve Cell", "restores a breath of Vitality and steadies focus"), ("Electrolyte Ampoule", "sharpens Resolve under suit stress")],
        "key": [("Override Keycard", "unlocks restricted bulkhead panels"), ("Maintenance Fob", "opens sealed service hatches")],
        "artefact": [("Telemetry Blackbox", "holds encrypted flight logs"), ("Beacon Core", "broadcasts a faint signal through interference")],
        "lore": [("Damaged Datapad", "records the last shift before the outage"), ("Hull Inspection Log", "flags structural stress no one reported")],
        "accessory": [("Dosimeter Badge", "tracks invisible radiation drift"), ("Magnetized Tether", "anchors you against sudden shear")],
    },
    "cyberpunk": {
        "weapon": [("Stun Knuckles", "ends a close scuffle quietly"), ("Micro-Blade", "slips cleanly past light defenses")],
        "armour": [("Weave Jacket", "turns aside stray glass and shrapnel"), ("Ballistic Liner", "absorbs the worst of a hard hit")],
        "consumable": [("Focus Stim", "steadies Resolve when ICE spikes"), ("Med-Patch", "closes minor cuts and restores Vitality")],
        "key": [("Ghost Passkey", "tricks local subnet locks"), ("Root Token", "bypasses low-tier security gates")],
        "artefact": [("Encrypted Shard", "carries code worth dying over"), ("Mirror Node", "bounces traces off your signal")],
        "lore": [("Corp Memo", "exposes a buried ledger transfer"), ("Burned Address List", "names contacts who vanished")],
        "accessory": [("Optic Filter", "cuts glare and spots hidden cams"), ("Signal Jammer", "buys seconds before drones lock on")],
    },
    "feline": {
        "weapon": [("Sharp Instinct", "keeps claws ready before teeth snap"), ("High Vantage", "gives you the drop in a tight corner")],
        "armour": [("Dense Winter Coat", "turns aside rain and briars"), ("Loose Scruff", "helps you slip out of a sudden grip")],
        "consumable": [("Salted Herring Scrap", "restores warmth and Vitality"), ("Warm Bread Crust", "takes the sharp edge off hunger")],
        "key": [("Bent Fence Gap", "opens a shortcut between courtyards"), ("Loose Cellar Grate", "slips beneath the street out of sight")],
        "artefact": [("Tarnished Brass Bell", "clinks softly from an old collar"), ("Glass Marble", "rolls straight toward hidden drafts")],
        "lore": [("Scent Trail", "marks who passed after the rain"), ("Torn Ribbon", "smells faintly of a warm doorway")],
        "accessory": [("Soft Wool Scrap", "holds a faint comforting scent"), ("Dry Awning Corner", "keeps fur out of the downpour")],
    },
    "mystery": {
        "weapon": [("Lead Sap", "settles stairwell ambushes fast"), ("Heavy Flashlight", "doubles as blind and bludgeon")],
        "armour": [("Worn Trenchcoat", "shrugs off drizzle and cold brick"), ("Leather Gloves", "keep prints and splinters off your hands")],
        "consumable": [("Flask of Rye", "steels Resolve on a cold night"), ("Thermos Coffee", "keeps your focus sharp past midnight")],
        "key": [("Brass Skeleton Key", "turns stubborn tenement latches"), ("Coatcheck Ticket", "claims something left behind in haste")],
        "artefact": [("Crumpled Matchbook", "holds a scribbled address inside"), ("Pawnshop Watch", "stopped at the exact wrong minute")],
        "lore": [("Case Dossier", "connects two names that should not meet"), ("Torn Ledger Page", "shows a payoff crossed out in ink")],
        "accessory": [("Silver Lighter", "throws brief light down dark halls"), ("Press Pass", "opens doors money alone cannot")],
    },
    "horror": {
        "weapon": [("Iron Poker", "gives reach against whatever waits"), ("Salt Pouch", "draws a quiet boundary on wet stone")],
        "armour": [("Heavy Wool Cloak", "keeps the creeping chill off your spine"), ("Bound Leather Satchel", "guards fragile charms inside")],
        "consumable": [("Laudanum Vial", "steadies Resolve against the dark"), ("Warm Tonic", "returns a sliver of Vitality")],
        "key": [("Rusted Crypt Key", "opens doors that protest being moved"), ("Signet Seal", "marks an old vow still honored here")],
        "artefact": [("Cracked Pocket Mirror", "catches movement behind you"), ("Bone Whistle", "carries further than a human voice")],
        "lore": [("Ashen Journal", "ends mid-sentence with a smudged date"), ("Prayer Slip", "bears names inked over older names")],
        "accessory": [("Tallow Stub", "buys ten minutes of shaky light"), ("Silver Rosary", "stays cold even inside your palm")],
    },
}

ROLE_CALLBACKS = [
    "The {role} in you reads the room before the rest of you admits there is danger.",
    "Old habits from your life as a {role} rise through your hands, practical and unwelcome.",
    "You notice what another traveler would miss because the road is speaking to the {role} you used to be.",
    "For a moment, the {role} returns: not as title, but as reflex.",
    "The scene asks for nerve, but your answer comes first from the {role}'s training.",
]

ROLE_CALLBACKS_BY_ROLE = {
    "cat": [
        "Your whiskers read the narrow draft before your eyes settle on its source.",
        "Every line of your shoulders coils low, weighing height, noise, and exit in a heartbeat.",
        "You catch the faint change in scent beneath the rain long before a human would notice.",
    ],
    "astronaut": [
        "Checklist discipline kicks in: seal integrity, tether line, oxygen margin, then curiosity.",
        "Years of orbital training flatten the panic into cold, countable steps.",
        "You read the shadows by light angle alone, measuring every risk against your suit clock.",
    ],
    "hacker": [
        "You scan the room like a leaky network: open ports, blind arcs, and quiet choke points.",
        "Your fingers twitch toward the deck edge, already mapping the easiest way to slip the trace.",
    ],
    "detective": [
        "Habit takes over—you look for what's missing before you study what's right in front of you.",
        "You clock the exits, the stains, and the alibis waiting to crack under one decent question.",
    ],
}

WOUND_CALLBACKS = [
    "The old wound returns as a bodily fact: {wound}, carried under the ribs rather than in memory.",
    "For one breath you are back inside {wound}, and the present has to wait its turn.",
    "The scene touches {wound} with a cold finger, and your next choice narrows.",
    "You thought {wound} had gone quiet. It had only learned patience.",
    "Something in the air names {wound} without words.",
]

DRIVE_CALLBACKS = [
    "Your {drive} does not speak grandly. It tightens your grip and keeps you moving.",
    "The road offers reasons to stop; your {drive} answers each one badly but firmly.",
    "You feel {drive} become less like motive and more like weather.",
    "At this pressure, {drive} is the only honest map you have left.",
    "Whatever else has changed, {drive} still knows the shape of forward.",
]

CONSEQUENCE_FRAGMENTS = [
    "What you did at {location} has reached {region} ahead of you, carried by {heard_by}.",
    "{witnessed_by} saw enough at {location} to make a shorter, harsher story of it.",
    "A debt opens from an earlier choice: {description}",
    "The local faction has adjusted its manners around what happened at {location}; this is not forgiveness.",
    "Someone repeats your action without your context, and the world judges the shorter version.",
    "The delayed cost arrives without ceremony: {description}",
    "A colder greeting waits near {location}; consequence has learned logistics.",
    "{location} remembers not the decision, but the damage pattern it left behind.",
]

# ── Overhaul v4 Systems additions ─────────────────────────────────────────────

THEME_KEYWORDS = {
    'forest': ['forest', 'wood', 'grove', 'trees', 'thicket', 'canopy', 'branch', 'foliage', 'green', 'leaf', 'twigs', 'pine', 'sap', 'bark'],
    'water': ['water', 'sea', 'ocean', 'drowned', 'sailor', 'ship', 'boat', 'lake', 'river', 'coast', 'causeways', 'surf', 'salt', 'reef', 'drown', 'wreck', 'cenote', 'tide'],
    'ruins': ['ruin', 'spire', 'temple', 'cathedral', 'tower', 'stone', 'basalt', 'milestone', 'statue', 'lintel', 'cairn', 'archway', 'obelisk', 'city', 'vanished', 'pueblo', 'excavation'],
    'stealth': ['spy', 'documents', 'stolen', 'thief', 'border', 'soldier', 'patrol', 'secret', 'hidden', 'cautious', 'sneak', 'war-torn', 'crosses', 'informant'],
    'cold': ['frost', 'ice', 'snow', 'winter', 'chill', 'glacier', 'frozen', 'gloom', 'cold', 'sour'],
    'space': ['space', 'mars', 'astronaut', 'orbit', 'rover', 'crater', 'shuttle', 'oxygen', 'vacuum', 'planet', 'cosmonaut', 'station', 'starship'],
    'cyber': ['cyber', 'hacker', 'neon', 'corporation', 'corp', 'matrix', 'terminal', 'tokyo', 'data', 'grid', 'network', 'deck'],
    'urban': ['alley', 'street', 'city', 'building', 'rain', 'pavement', 'brick', 'gutter', 'cat', 'rooftop', 'docks', 'subway', 'bar'],
    'investigation': ['detective', 'murder', 'killer', 'crime', 'clue', 'evidence', 'police', 'alibi', 'investigator', 'noir', 'suspect', 'case']
}

MOTIFS = {
    'broken_mirrors': {
        'low': "A tiny shard of silvered glass catches the light in the dirt, reflecting a fractured sky.",
        'medium': "Cracked glass fragments catch the light at your feet, showing your face split into unrecognizable halves.",
        'high': "A shattered mirror hangs askew nearby, its sharp shards shivering in the wind like a silent scream."
    },
    'distant_bells': {
        'low': "A faint, brass chime sounds from somewhere beyond the ridge, fading quickly.",
        'medium': "The iron bell of a distant chapel tolls three slow, heavy strokes through the fog.",
        'high': "A deafening, rhythmic tolling echoes off the surrounding stone, filling the air with the taste of old bronze."
    },
    'black_dust': {
        'low': "A fine layer of soot-like ash covers the nearby surfaces.",
        'medium': "Black, upward-dripping residue pools in the deep hollows of the path.",
        'high': "A dark, choking smoke rises from the dry soil, smelling of ancient lightning."
    },
    'water_marks': {
        'low': "A damp outline showing high-water levels stains the nearest vertical stone.",
        'medium': "Upward-dripping moisture pools on the underside of the rock overhead.",
        'high': "Water seeps directly from the dry grain of the wood, carrying the cold smell of old salt."
    },
    'cosmic_telemetry': {
        'low': "A faint pulse of telemetry static hums through your headset audio, then settles.",
        'medium': "The oxygen gauge flickers in the corner of your HUD, ticking against the cold vacuum.",
        'high': "A harsh warning chime blares inside your helmet, signaling critical atmospheric loss."
    },
    'cyber_glitch': {
        'low': "A faint chromatic fringe ripples across your optical feed before snapping clear.",
        'medium': "Sub-audible data carrier hum vibrates along your neural cables.",
        'high': "Warning icons flash in scarlet across your vision as hostile ICE sweeps the subnet."
    },
    'feline_scent': {
        'low': "The scent of woodsmoke and damp stone drifts on the night air.",
        'medium': "Whiskers twitch as a faint rustling stirs behind the wooden crates.",
        'high': "A sharp, distant bark cuts through the fog, putting every claw on alert."
    },
    'noir_shadows': {
        'low': "Rain taps a relentless rhythm against the dripping iron fire escape.",
        'medium': "A streak of yellow streetlight catches the edge of a trenchcoat down the block.",
        'high': "The sharp metallic click of a revolver cocking echoes through the stairwell."
    }
}

MOTIF_VARIANTS = {
    'broken_mirrors': {
        'low': [
            "A tiny shard of silvered glass catches the light in the dirt, reflecting a fractured sky.",
            "Somewhere nearby, a hairline crack ticks quietly in cooling glass.",
        ],
        'medium': [
            "Cracked glass fragments catch the light at your feet, showing your face split into unrecognizable halves.",
            "A tarnished pane reflects a room a fraction of a second out of step with your movement.",
        ],
        'high': [
            "A shattered mirror hangs askew nearby, its sharp shards shivering in the wind like a silent scream.",
            "Every glint of broken glass feels like an eye blinking open in the dark.",
        ],
    },
    'distant_bells': {
        'low': [
            "A faint, brass chime sounds from somewhere beyond the ridge, fading quickly.",
            "Far off, a small bell answers the wind with a single hesitant brass note.",
        ],
        'medium': [
            "The iron bell of a distant chapel tolls three slow, heavy strokes through the fog.",
            "A muffled bronze chime rolls low across the ground, counting an hour no one asked for.",
        ],
        'high': [
            "A deafening, rhythmic tolling echoes off the surrounding stone, filling the air with the taste of old bronze.",
            "The bellhammer strikes again and again, deafening in its urgency, shaking dust from every ledge.",
        ],
    },
    'black_dust': {
        'low': [
            "A fine layer of soot-like ash covers the nearby surfaces.",
            "Dry cinders drift lazily across the ground, leaving faint grey seams.",
        ],
        'medium': [
            "Black, soot-heavy residue pools in the deep hollows of the path.",
            "Charcoal flecks cling to your sleeves, smelling faintly of damp hearth-fires.",
        ],
        'high': [
            "A dark, choking smoke rises from the dry soil, smelling of ancient lightning.",
            "Ash whorls upward in sharp gusts, turning every breath bitter.",
        ],
    },
    'water_marks': {
        'low': [
            "A damp outline showing high-water levels stains the nearest vertical stone.",
            "Pale salt rings trace where earlier tides once climbed and retreated.",
        ],
        'medium': [
            "Cold moisture beads along the underside of the overhang, dripping in slow sequence.",
            "Dark tide-lines cut across the timber lower than yesterday's rain should reach.",
        ],
        'high': [
            "Water seeps directly from the dry grain of the wood, carrying the cold smell of old salt.",
            "A steady hiss of rising damp turns every hollow underfoot slick and treacherous.",
        ],
    },
    'cosmic_telemetry': {
        'low': [
            "A faint pulse of telemetry static hums through your headset audio, then settles.",
            "Green status ticks scroll quietly across the corner of your visor display.",
        ],
        'medium': [
            "The oxygen gauge flickers in the corner of your HUD, ticking against the cold vacuum.",
            "An intermittent carrier wave chirps across the dead channel before slipping back to white noise.",
        ],
        'high': [
            "A harsh warning chime blares inside your helmet, signaling critical atmospheric loss.",
            "Red caution icons pulse across your faceplate as radiation readings spike.",
        ],
    },
    'cyber_glitch': {
        'low': [
            "A faint chromatic fringe ripples across your optical feed before snapping clear.",
            "Sub-audible carrier clicks tick softly along the edge of the local mesh.",
        ],
        'medium': [
            "Sub-audible data carrier hum vibrates along your neural cables.",
            "A ghosted packet header briefly tags your periphery before vanishing into noise.",
        ],
        'high': [
            "Warning icons flash in scarlet across your vision as hostile ICE sweeps the subnet.",
            "Heat rises behind your temple as counter-intrusion probes hammer the outer firewall.",
        ],
    },
    'feline_scent': {
        'low': [
            "The scent of woodsmoke and damp stone drifts on the night air.",
            "A cool breeze carries sharp notes of wet brick, moss, and distant kitchen grease.",
        ],
        'medium': [
            "Whiskers twitch as a faint rustling stirs behind the wooden crates.",
            "Two overlapping scent marks clash along the damp stone, one fresh enough to prickle.",
        ],
        'high': [
            "A sharp, distant bark cuts through the fog, putting every claw on alert.",
            "Every hair along your spine lifts as heavy footsteps scrape suddenly closer.",
        ],
    },
    'noir_shadows': {
        'low': [
            "Rain taps a relentless rhythm against the dripping iron fire escape.",
            "Yellow streetlamp glare stretches thin across the slick pavement.",
        ],
        'medium': [
            "A streak of yellow streetlight catches the edge of a trenchcoat down the block.",
            "Cigarette smoke hangs blue and stubborn beneath the awning light.",
        ],
        'high': [
            "The sharp metallic click of a revolver cocking echoes through the stairwell.",
            "Headlights sweep across the brick wall, pinning your shadow for one exposed second.",
        ],
    },
}

# Rich variant templates for the story beats. Keys are beats, values are lists of templates.
PROSE_TEMPLATES = {
    'discovery': [
        {
            'format': "sensory_first",
            'intro': "Under the {weather} of the {location}, a quiet detail presents itself. {motif_text}",
            'body': "Your decision to {action_verb} leads you directly to {object_name}. The {location_noun} feels less like a new path and more like a line drawn by someone who knew you were coming.",
            'beat': "Here, the {features[0]} has been left exposed, bearing the markings of the {faction}.",
            'hook': "The next useful truth remains buried somewhere in this {location_noun}."
        },
        {
            'format': "action_first",
            'intro': "You choose to {action_verb} near the {features[0]}, forcing the {location_noun} to yield a response.",
            'body': "The {object_name} catches the light. {motif_text} In the surrounding {region}, where the {faction} holds sway, details do not hide without a purpose.",
            'beat': "A careful inspection reveals a physical trace: {description_detail}.",
            'hook': "What you did here will not stay quiet for long."
        }
    ],
    'encounter': [
        {
            'format': "observational",
            'intro': "The {features[0]} at the {location_noun} is not empty. {motif_text}",
            'body': "A figure steps from the shadow of the {features[0]}. It is {npc_name}, a {npc_archetype} whose eyes are already counting your gear.",
            'beat': "{npc_tic_text} {npc_memory_text} \"I know what path you have walked,\" they whisper. \"{npc_dialogue}\"",
            'hook': "{npc_short_name} watches you closely, waiting to see if your silence matches your reputation."
        },
        {
            'format': "tense",
            'intro': "The tension at the {location_noun} thickens as {weather} settles over the {features[0]}.",
            'body': "You confront {npc_name} by the {features[0]}, the {object_name} still between you. They stand as a {npc_archetype} who knows what faction holds the road here.",
            'beat': "{npc_tic_text} {npc_memory_text} \"If you came for answers,\" they say, \"speak with the {faction} first.\" {npc_dialogue}",
            'hook': "The space between you remains narrow and cold."
        }
    ],
    'obstacle': [
        {
            'format': "tense",
            'intro': "The path forward through the {location_noun} is blocked. {motif_text}",
            'body': "The {features[0]} forms a barrier that your map maker's eye did not account for. Attempting to {action_verb} here will leave an obvious trail for the {faction} to follow.",
            'beat': "A heavy barrier of wood and iron blocks the line; forcing it will require Strength or Cunning.",
            'hook': "The road demands a price, and the nearest witnesses are already watching."
        },
        {
            'format': "reflective",
            'intro': "Your history as a {role} taught you to look for the structural weakness in any block. {motif_text}",
            'body': "You check the obstruction at the {location_noun}. The {object_name} offers a leverage point, but the memory of {wound} makes you pause.",
            'beat': "The block at the {features[0]} is deliberate; the {faction} clearly intended to seal this route.",
            'hook': "You must decide what you are willing to break to pass."
        }
    ],
    'revelation': [
        {
            'format': "reflective",
            'intro': "A moment of stillness catches you at the {location_noun}. {motif_text}",
            'body': "By the light of the {weather}, the true nature of the {object_name} becomes legible. Your wound, {wound}, echoes in the silence.",
            'beat': "The {features[0]} reveals a hidden truth: {description_detail}. The {faction} has been active here, and their records are incomplete.",
            'hook': "The truth is yours now, but its weight is already shifting."
        },
        {
            'format': "observational",
            'intro': "You study the {object_name} under the shade of the {features[0]}.",
            'body': "The details align. What you wanted to find at the {location_noun} is gone, but this place leaves a different answer: {description_detail}.",
            'beat': "A local sign matches the rumors about {faction} in {region}.",
            'hook': "You have the line; now you must choose where it leads."
        }
    ],
    'transition': [
        {
            'format': "action_first",
            'intro': "You press onward, leaving the {location_noun} behind as the {weather} worsens.",
            'body': "Your choice to {action_verb} opens a line out of the area. {motif_text} Your reputation as {reputation} travels faster than your boots.",
            'beat': "A narrow causeway leading toward {region} becomes visible near the {features[0]}.",
            'hook': "The next stretch of road waits, unmapped and silent."
        },
        {
            'format': "sensory_first",
            'intro': "The light shifts over the {features[0]}, indicating that your time at the {location_noun} is done. {motif_text}",
            'body': "You map a route past the {object_name}. The {faction} patrols the border, but the {role} in you knows how to read the landscape for exits.",
            'beat': "The path shifts toward a new region, leaving the old marks behind.",
            'hook': "Ahead lies the boundary of {region}."
        }
    ],
    'conflict': [
        {
            'format': "tense",
            'intro': "Danger stops being atmospheric at the {location_noun}. {motif_text}",
            'body': "The sound of steel or shouting echoes near the {features[0]}. You face the threat with the {object_name} in hand, your drive for {drive} tightening your grip.",
            'beat': "The clash costs you; pain blooms under the ribs as the patrol closes the exits.",
            'hook': "The conflict is active, and only force or quick movement will resolve it."
        },
        {
            'format': "action_first",
            'intro': "You strike first by the {features[0]}, choosing the aggressive line before the {location_noun} can turn against you.",
            'body': "Your actions at the {location_noun} are witnessed by the {faction}. {motif_text} The cost of this confrontation is written on the road.",
            'beat': "The clash is brief but violent, leaving marks on the stone and your body.",
            'hook': "The echoes of this violence will reach the next town before you do."
        }
    ],
    'rest': [
        {
            'format': "reflective",
            'intro': "For a short while, the {location_noun} gives you cover under the {weather}. {motif_text}",
            'body': "You rest by the hearth or the treeline, counting your wounds. You look at your {object_name}, letting {wound} fade into the quiet background.",
            'beat': "Your stats show the cost of the road, but the silence here is a temporary shield.",
            'hook': "The road is waiting, but for now, you breathe."
        },
        {
            'format': "observational",
            'intro': "The quiet at the {location_noun} holds. {motif_text}",
            'body': "You take shelter near the {features[0]}, checking your supplies. In {region}, the local rumors about {faction} feel distant for a moment.",
            'beat': "You update your notes or your map, tracing the lines of where you have bled.",
            'hook': "The silence will break when the dawn comes."
        }
    ]
}

PREMISE_NOUN_PHRASING = {
    'sister': ('your sister', 'person'),
    'brother': ('your brother', 'person'),
    'father': ('your father', 'person'),
    'mother': ('your mother', 'person'),
    'friend': ('your friend', 'person'),
    'god': ('the drowned god', 'person'),
    'fighter': ('your identity as a fighter', 'person'),
    'cartographer': ('your identity as a cartographer', 'person'),
    'sailor': ('your identity as a sailor', 'person'),
    'spy': ('your identity as a spy', 'person'),
    'healer': ('your identity as a healer', 'person'),
    'astronaut': ('your astronaut training', 'person'),
    'hacker': ('your cybernetic deck', 'person'),
    'detective': ('your detective instinct', 'person'),
    'cat': ('your keen senses', 'person'),
    'owner': ('your lost owner', 'person'),
    'city': ('the vanished city', 'place'),
    'border': ('the war-torn border', 'place'),
    'forest': ('the frost-bitten forest', 'place'),
    'ruins': ('the plague ruins', 'place'),
    'mars': ('the desolate surface of Mars', 'place'),
    'alley': ('the rainy alley', 'place'),
    'corporation': ('the corporate mainframe', 'place'),
    'cure': ('the cure', 'object'),
    'oxygen': ('the emergency oxygen', 'object'),
    'documents': ('the stolen documents', 'object'),
    'rumors': ('the rumors', 'object'),
    'rumor': ('the dark rumor', 'object'),
}

