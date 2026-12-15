"""Validate the modal verbs bank and write it as JSON. Usage: python3 build_modals.py ../modals.json"""
import json, sys, collections
from common import L
from m_common import MISTAKES
import m_ability, m_obligation, m_possibility

UNITS = m_ability.UNITS + m_obligation.UNITS + m_possibility.UNITS + m_possibility.PAST_UNITS
LEVELS = ["A1", "A2", "B1", "B2", "C1"]
GROUPS = {"ability": L("Ability and permission", "Capacité et permission"),
          "obligation": L("Obligation, advice and necessity", "Obligation, conseil et nécessité"),
          "possibility": L("Possibility and deduction", "Possibilité et déduction"),
          "past": L("Modals in the past", "Les modaux au passé")}
errors, ids, used = [], set(), collections.Counter()
for u in UNITS:
    if u["group"] not in GROUPS: errors.append(u["id"] + " bad group")
    for m in u["commonMistakes"]:
        if m not in MISTAKES: errors.append(f"{u['id']}: unknown mistake {m}")
        used[m] += 1
    for it in u["items"]:
        it["unit"] = u["id"]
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
        if it["type"] == "gap":
            n = it["prompt"].count("___")
            if not n: errors.append(it["id"] + " no gap")
            for a in it["answers"]:
                if n > 1 and a.count(" / ") != n - 1 and len(it["answers"]) == 1: errors.append(it["id"] + " gap count")
        if it["type"] == "mcq" and len(it["options"]) < 2: errors.append(it["id"] + " few options")
        if it["type"] == "fix" and it["prompt"] in it["answers"]: errors.append(it["id"] + " fix unchanged")
        norm = lambda s: s.lower().strip().rstrip(".!?")
        for w in it.get("commonWrong", []):
            if norm(w["text"]) in [norm(a) for a in it["answers"]]: errors.append(it["id"] + " wrong==right: " + w["text"])
        for k in ("en", "fr"):
            if not it["explanation"].get(k): errors.append(it["id"] + " missing " + k)
for m in MISTAKES:
    if not used[m]: print("unused mistake:", m)
if errors:
    print("\n".join(errors)); sys.exit(1)

bank = {
    "meta": {
        "topic": "modals",
        "title": L("English modal verbs: content bank", "Les verbes modaux en anglais : banque de contenus"),
        "version": "1.0.0",
        "updated": "2026-12-13",
        "languages": ["en", "fr"],
        "levels": LEVELS,
        "groups": GROUPS,
        "contexts": {"work": L("Work", "Travail"), "daily": L("Daily life", "Vie quotidienne")},
        "itemTypes": {
            "gap": L("Fill the gap using the words in brackets.", "Complétez avec les mots entre parenthèses."),
            "mcq": L("Choose the right answer.", "Choisissez la bonne réponse."),
            "fix": L("Find and correct the mistake.", "Trouvez et corrigez l'erreur."),
            "transform": L("Rewrite the sentence.", "Réécrivez la phrase."),
        },
        "scaleKinds": {"certainty": L("How sure?", "Quel degré de certitude ?"),
                       "obligation": L("How strong?", "Quelle force ?"),
                       "ability": L("Ability", "Capacité"),
                       "politeness": L("How polite?", "Quel degré de politesse ?")},
        "answerMatching": "Same rules as tenses.json: lower-case, trim, collapse spaces, drop final punctuation, treat ' and ’ the same, expand contractions on both sides ('ll, 're, 's, 've, 'm, 'd → would/had, n't → not). Also treat cannot = can not = can't, won't = will not, shan't = shall not. Two-gap items use ' / ' between gaps. A wrong answer not in commonWrong shows the item explanation plus the generic 'wrong_modal' note.",
        "schemaNote": "Same unit shape as tenses.json, with 'units' in place of 'tenses' and 'unit' in place of 'tense' on items. timeline is null; 'scale' (kind + points 0-100) can be drawn instead.",
        "counts": {},
    },
    "mistakes": MISTAKES,
    "units": UNITS,
}
c = collections.Counter(); lv = collections.Counter(); ty = collections.Counter()
for u in UNITS:
    c[u["id"]] = len(u["items"])
    for it in u["items"]: lv[it["level"]] += 1; ty[it["type"]] += 1
bank["meta"]["counts"] = {"units": len(UNITS), "items": sum(c.values()), "mistakes": len(MISTAKES),
                          "byLevel": {l: lv[l] for l in LEVELS}, "byType": dict(ty)}
from pattern_fr import add_fr; add_fr(bank, "units")
json.dump(bank, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(json.dumps(bank["meta"]["counts"])); print(dict(c))
