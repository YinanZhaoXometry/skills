# Batch module template for run_batches.py. Copy to <work>/batches/bNN_<theme>.py.
# You (the agent) write the content below AFTER reading the raw notes of these themes.
# Keys are raw note names without the 'raw.<source>.' prefix, e.g. '2014.10910'.

BATCH = 5                          # number shown in the log
THEMES = ['architecture']          # themes from themes.json handled by this batch
LABEL = 'Architecture: services, databases, performance'
NEW_CATEGORIES = ['architecture']  # added to AGENTS.md if missing
C = 'wiki.concept.architecture.'
DEFAULT_HUBS = [C + 'architecture-principles']   # hub links for sources without a POSTS entry

# Per source: (hub pages, key points or None, dated note or None).
# Sources with key points get a hand-written summary; the rest get an extractive
# gist that is labelled "not hand-reviewed".
POSTS = {
    '2014.10910': ([C + 'architecture-principles'],
                   ['First key point, specific and cited by the summary page.', 'Second key point.'],
                   'Written in 2014; since then <what changed>.'),
}

# New concept pages: (name, title, desc, type, sources, body). create() never overwrites.
CONCEPTS = [
    (C + 'architecture-principles', 'Architecture principles', 'One-line summary used in the index',
     'concept', ['raw.SOURCE.2014.10910'], """
# Architecture principles

- Claim, attributed and cited ([[raw.SOURCE.2014.10910]]).

> [!warning] Contradiction — <topic>
> - [[raw.SOURCE.2012.1234]] (2012) says ...
> - [[raw.SOURCE.2014.10910]] (2014) says ...
>
> **Prefer the 2014 view.** <why>.

> [!note] Dated
> - <claim> (2014); since <year/version> <what changed>.
"""),
]

# Append-once sections on existing pages: (page, add_sources, marker, markdown).
EXTENDS = [
    # ('wiki.concept.networking.tcp', ['raw.SOURCE.2014.10910'], 'b05-tcp', '## From batch 5\n- ...'),
]

PEOPLE_SRC = []    # raw keys cited by PEOPLE bullets
PEOPLE = []        # bullets for the people page (--people), section "Recurring themes"
OVERVIEW = {}      # {'Section heading': ['- bullet', ...]} added to wiki.overview
FLAGS = 'contradictions: ...; dated: ...'   # one line for the log
