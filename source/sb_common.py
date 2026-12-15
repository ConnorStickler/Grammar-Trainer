"""Mistake library for the sentence basics content bank."""
from common import L

MISTAKES = {
    "wrong_sentence": L(
        "Check the basic pattern: subject + verb + object, then place, then time. Every sentence needs a subject (It's raining). Commands use the base verb with no subject; suggestions use Let's + base verb.",
        "Vérifiez le schéma de base : sujet + verbe + complément, puis lieu, puis temps. Toute phrase a un sujet (It's raining). Les consignes emploient la base verbale sans sujet ; les suggestions, Let's + base verbale."),
    "svo_order": L(
        "English order is fixed: subject + verb + object. It shows who does what: The dog bit the man ≠ The man bit the dog. No inversion after a time phrase: Every morning my father drinks coffee.",
        "L'ordre anglais est fixe : sujet + verbe + complément. C'est lui qui indique qui fait quoi : The dog bit the man ≠ The man bit the dog. Pas d'inversion après un complément de temps : Every morning my father drinks coffee."),
    "verb_object_split": L(
        "Don't put a word between the verb and its object: I like football very much (not I like very much football). She speaks English well (not She speaks well English).",
        "On ne sépare pas le verbe de son complément : I like football very much (et non « I like very much football »). She speaks English well (et non « She speaks well English »)."),
    "place_time": L(
        "Place usually comes before time: I go to work every day (not I go every day to work). We met at the station at six.",
        "Le lieu vient généralement avant le temps : I go to work every day (et non « I go every day to work »). We met at the station at six."),
    "two_objects_order": L(
        "Two objects: verb + person + thing (Send me the file), or verb + thing + to / for + person (Send the file to me). With it or them, use to / for: Give it to me (not Give me it, not Give to me it).",
        "Deux compléments : verbe + personne + chose (Send me the file), ou verbe + chose + to / for + personne (Send the file to me). Avec it ou them, on emploie to / for : Give it to me (ni « Give me it », ni « Give to me it »)."),
    "to_for": L(
        "give, send, show, lend, sell, tell + to; buy, make, get, cook, book + for: I sent a card to Ana. I bought a card for Ana.",
        "give, send, show, lend, sell, tell + to ; buy, make, get, cook, book + for : I sent a card to Ana. I bought a card for Ana."),
    "explain_to": L(
        "explain, describe, suggest, say, introduce never take the person directly: Explain the problem to me (not Explain me the problem). Introduce you to my colleague (not Introduce you my colleague).",
        "explain, describe, suggest, say, introduce ne prennent jamais la personne directement : Explain the problem to me (et non « Explain me the problem »). Introduce you to my colleague (et non « Introduce you my colleague »)."),
    "subject_missing": L(
        "Every English sentence needs a subject. When nothing does the action, use it: It's raining. It's important to rest. It takes an hour. Never just 'Is raining'.",
        "Toute phrase anglaise a besoin d'un sujet. Quand personne ne fait l'action, on emploie it : It's raining. It's important to rest. It takes an hour. Jamais « Is raining » tout seul."),
    "there_vs_it": L(
        "Il y a + noun = there is / there are: There's a problem. It is for weather, time, distance and ideas: It's cold. It's far. Not 'It has a problem'.",
        "Il y a + nom = there is / there are : There's a problem. It sert pour la météo, l'heure, la distance et les idées : It's cold. It's far. Pas « It has a problem »."),
    "be_age": L(
        "Age uses be: I'm 25 / I'm 25 years old (not I have 25 years, not I'm 25 years). Ask How old are you?",
        "L'âge se dit avec be : I'm 25 / I'm 25 years old (ni « I have 25 years », ni « I'm 25 years »). On demande How old are you?"),
    "be_feelings": L(
        "be + hungry, thirsty, cold, hot, afraid, right, wrong, lucky: I'm hungry. You're right. Not 'I have hunger' or 'You have right'. Careful: I have a cold = j'ai un rhume.",
        "be + hungry, thirsty, cold, hot, afraid, right, wrong, lucky : I'm hungry. You're right. Pas « I have hunger » ni « You have right ». Attention : I have a cold = j'ai un rhume."),
    "imperative_form": L(
        "The imperative is the base verb with no subject and no to: Close the door. Be careful. Negative: Don't + base verb: Don't touch, Don't be late (not No touch, Not open, Don't to forget). Always / never go first: Never leave it.",
        "L'impératif est la base verbale, sans sujet ni to : Close the door. Be careful. Négatif : Don't + base verbale : Don't touch, Don't be late (et non « No touch », « Not open », « Don't to forget »). Always / never se placent en tête : Never leave it."),
    "imperative_polite": L(
        "A bare imperative can sound rude to a colleague or a stranger. Soften it: Could you close the window? / Would you mind closing...? / Please close the window.",
        "Un impératif seul peut paraître brusque avec un collègue ou un inconnu. On l'adoucit : Could you close the window? / Would you mind closing...? / Please close the window."),
    "lets_form": L(
        "Let's + base verb, with no to and no -ing: Let's go. Negative: Let's not + base verb (not Let's don't). Let me = allow me / I'll do it: Let me help you.",
        "Let's + base verbale, sans to ni -ing : Let's go. Négatif : Let's not + base verbale (et non « Let's don't »). Let me = laisse-moi / je m'en occupe : Let me help you."),
    "suggestion_forms": L(
        "Shall we / Why don't we + base verb: Why don't we ask? How about / What about + -ing: How about going out? Not 'How about go' or 'Why don't we to ask'.",
        "Shall we / Why don't we + base verbale : Why don't we ask? How about / What about + -ing : How about going out? Pas « How about go » ni « Why don't we to ask »."),
    "what_a_how": L(
        "What a + singular noun: What a day! What + plural or uncountable noun, no a: What nice people! What awful weather! How + adjective or adverb: How kind! Not 'How a', not 'What a weather'.",
        "What a + nom singulier : What a day! What + nom pluriel ou indénombrable, sans a : What nice people! What awful weather! How + adjectif ou adverbe : How kind! Ni « How a », ni « What a weather »."),
    "so_such": L(
        "so + adjective or adverb: so hot, so fast. such (a) + (adjective) + noun: such a long day, such bad weather, such nice people. Not 'so a' or 'such hot'.",
        "so + adjectif ou adverbe : so hot, so fast. such (a) + (adjectif) + nom : such a long day, such bad weather, such nice people. Ni « so a », ni « such hot »."),
}
