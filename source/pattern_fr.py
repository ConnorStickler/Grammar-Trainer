"""French versions of form patterns. Patterns are formulas with English grammar words
("subject + have/has + past participle"); in French mode those words must be French.
add_fr(bank) turns every string pattern whose French differs into {"en": ..., "fr": ...}.
Whole-pattern overrides come first, then term replacements (longest first)."""
import re

WHOLE = {
    "(same changes)": "(mêmes changements)",
    "(same rules)": "(mêmes règles)",
    "(see reported questions)": "(voir les questions rapportées)",
    "Indirect questions: Could you tell me where + subject + verb?": "Questions indirectes : Could you tell me where + sujet + verbe ?",
    "subject + mustn't + base verb (forbidden) · subject + don't/doesn't have to (not necessary)":
        "sujet + mustn't + base verbale (interdit) · sujet + don't/doesn't have to (pas nécessaire)",
    "Do/Does + subject + have to + base verb? (Must I...? is formal)":
        "Do/Does + sujet + have to + base verbale ? (Must I...? est soutenu)",
    "am/is/are + verb-ing (arrangement) · present simple (timetable)":
        "am/is/are + verbe-ing (rendez-vous prévu) · présent simple (horaires)",
    "Unless + affirmative verb (= if + negative)": "Unless + verbe affirmatif (= if + négation)",
    "unless / as long as / provided (that) / in case + present, result":
        "unless / as long as / provided (that) / in case + présent, conséquence",
    "wish + past simple (now) · wish + had + past participle (past) · wish + would (habits)":
        "wish + prétérit (présent) · wish + had + participe passé (passé) · wish + would (habitudes)",
    "If + had + past participle, would + base verb (now) · If + past simple, would have + past participle":
        "If + had + participe passé, would + base verbale (présent) · If + prétérit, would have + participe passé",
    "subject + have / get (any tense) + object + past participle":
        "sujet + have / get (à tous les temps) + objet + participe passé",
    "subject + be + past participle (+ by + agent / + with + tool)":
        "sujet + be + participe passé (+ by + agent / + with + outil)",
    "subject + verb-ed (or irregular past)": "sujet + verbe-ed (ou passé irrégulier)",
    "agree/offer/promise/refuse + to · advise/remind/warn/invite + person + to · deny/admit/suggest/recommend + -ing · apologise for / insist on + -ing":
        "agree/offer/promise/refuse + to · advise/remind/warn/invite + personne + to · deny/admit/suggest/recommend + -ing · apologise for / insist on + -ing",
}

TERMS = [
    ("backshifted negative", "négation décalée dans le passé"),
    ("backshifted verb", "verbe décalé dans le passé"),
    ("negative verb", "verbe à la forme négative"),
    ("past participle", "participe passé"),
    ("base verb", "base verbale"),
    ("past simple", "prétérit"),
    ("present simple", "présent simple"),
    ("wh-word", "mot interrogatif"),
    ("(permission)", "(permission)"),
    ("Subject", "Sujet"),
    ("subject", "sujet"),
    ("verb-ing", "verbe-ing"),
    ("verb-s", "verbe-s"),
    ("object", "objet"),
    ("person", "personne"),
    ("clause", "proposition"),
    ("present", "présent"),
    ("Modal", "Modal"),
    ("modal", "modal"),
    ("verb", "verbe"),
]


def to_fr(p):
    if p in WHOLE:
        return WHOLE[p]
    out = p
    for en, fr in TERMS:
        out = re.sub(r"(?<![\w-])" + re.escape(en) + r"(?![\w])", fr, out)
    return out


def add_fr(bank, key):
    for u in bank[key]:
        for row in (u.get("form") or {}).values():
            p = row.get("pattern") if isinstance(row, dict) else None
            if isinstance(p, str):
                fr = to_fr(p)
                if fr != p:
                    row["pattern"] = {"en": p, "fr": fr}
    return bank
