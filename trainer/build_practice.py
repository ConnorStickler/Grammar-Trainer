"""Inline tenses.json + modals.json + conditionals.json (as {"tenses":..,"modals":..,"conditionals":..}) and three.js (vendor/, MIT, r159: the flashcard desk) into practice.src.html -> ../index.html (self-contained, offline)."""
import json, pathlib, sys
here = pathlib.Path(__file__).resolve().parent
data = {k: json.loads((here.parent / "content" / f"{k}.json").read_text(encoding="utf-8")) for k in ("tenses", "modals", "conditionals", "passive", "reported", "articles", "gerunds", "relative", "questions", "comparatives", "prepositions", "linking", "pronouns", "adjectives", "phrasal", "emphasis", "unreal", "participles", "basics")}
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
src = (here / "practice.src.html").read_text(encoding="utf-8")
assert src.count("/*DATA*/") == 1
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / "index.html"
three = (here / "vendor" / "three.min.js").read_text(encoding="utf-8")
assert src.count("/*THREE*/") == 1 and "</script" not in three.lower()
out.write_text(src.replace("/*DATA*/", blob).replace("/*THREE*/", three), encoding="utf-8")
print("wrote", out, out.stat().st_size, "bytes")
