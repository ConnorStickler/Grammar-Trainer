import json, sys, collections
from common import MISTAKES, L
import t_present, t_past, t_future

TENSES = t_present.TENSES + t_past.TENSES + t_future.TENSES
LEVELS = ["A1", "A2", "B1", "B2", "C1"]
errors = []
ids = set()
used = collections.Counter()
for t in TENSES:
    for m in t["commonMistakes"]:
        if m not in MISTAKES: errors.append(f"{t['id']}: unknown mistake {m}")
        used[m] += 1
    for it in t["items"]:
        it["tense"] = t["id"]
        if it["id"] in ids: errors.append("dup id " + it["id"])
        ids.add(it["id"])
        if it["level"] not in LEVELS: errors.append(it["id"] + " bad level")
        refs = [w["mistake"] for w in it.get("commonWrong", [])]
        refs += [o["mistake"] for o in it.get("options", []) if not o["correct"]]
        if "mistake" in it: refs.append(it["mistake"])
        for r in refs:
            if r not in MISTAKES: errors.append(f"{it['id']}: unknown mistake {r}")
            used[r] += 1
        if it["type"] in ("gap", "fix", "transform") and not it["answers"]: errors.append(it["id"] + " no answers")
        if it["type"] == "gap" and "___" not in it["prompt"]: errors.append(it["id"] + " no gap")
        if it["type"] == "mcq" and len(it["options"]) < 2: errors.append(it["id"] + " few options")
        if it["type"] == "fix" and it["prompt"] in it["answers"]: errors.append(it["id"] + " fix unchanged")
        for k in ("en", "fr"):
            if not it["explanation"].get(k): errors.append(it["id"] + " missing " + k)
for m in MISTAKES:
    if not used[m]: print("unused mistake:", m)
if errors:
    print("\n".join(errors)); sys.exit(1)

bank = {
    "meta": {
        "title": L("English tenses: content bank", "Les temps en anglais : banque de contenus"),
        "version": "1.0.0",
        "updated": "2026-12-11",
        "languages": ["en", "fr"],
        "levels": LEVELS,
        "groups": {"present": L("Present", "Présent"), "past": L("Past", "Passé"), "future": L("Future", "Futur")},
        "contexts": {"work": L("Work", "Travail"), "daily": L("Daily life", "Vie quotidienne")},
        "itemTypes": {
            "gap": L("Fill the gap with the verb in brackets.", "Complétez avec le verbe entre parenthèses."),
            "mcq": L("Choose the right answer.", "Choisissez la bonne réponse."),
            "fix": L("Find and correct the mistake.", "Trouvez et corrigez l'erreur."),
            "transform": L("Rewrite the sentence.", "Réécrivez la phrase."),
        },
        "answerMatching": "Compare after lower-casing, trimming, collapsing spaces, dropping final punctuation and treating ' and ’ the same. Expand contractions on both sides ('ll→ will, 're→ are, 's→ is/has, 've→ have, 'm→ am, n't→ not) before comparing. For two-gap items, answers use ' / ' between gaps. Any wrong answer not in commonWrong shows the item explanation plus the generic 'wrong_tense' note.",
        "counts": {},
    },
    "mistakes": MISTAKES,
    "tenses": TENSES,
}
c = collections.Counter(); lv = collections.Counter(); ty = collections.Counter()
for t in TENSES:
    c[t["id"]] = len(t["items"])
    for it in t["items"]: lv[it["level"]] += 1; ty[it["type"]] += 1
bank["meta"]["counts"] = {"tenses": len(TENSES), "items": sum(c.values()), "mistakes": len(MISTAKES),
                          "byLevel": {l: lv[l] for l in LEVELS}, "byType": dict(ty)}
from pattern_fr import add_fr; add_fr(bank, "tenses")
json.dump(bank, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(json.dumps(bank["meta"]["counts"], indent=0)); print(dict(c))
