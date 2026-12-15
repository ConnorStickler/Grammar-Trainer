"""Mistake library for the unreal past and subjunctive content bank."""
from common import L

MISTAKES = {
    "wrong_unreal": L(
        "Is the situation real or imaginary? For imaginary or wished-for situations, English moves one tense back (past for now, past perfect for the past). After suggest, insist and essential that, use the base verb.",
        "La situation est-elle réelle ou imaginaire ? Pour l'imaginaire ou le souhait, l'anglais recule d'un temps (passé pour le présent, past perfect pour le passé). Après suggest, insist et essential that, on emploie la base verbale."),
    "its_time_past": L(
        "It's time / It's high time / It's about time + subject + PAST simple, even though it means now: It's time we left. It's high time you found a job. Not 'It's time we leave'.",
        "It's time / It's high time / It's about time + sujet + PRÉTÉRIT, même si le sens est présent : It's time we left. It's high time you found a job. Pas « It's time we leave »."),
    "its_time_to": L(
        "Without a subject, use to + verb: It's time to go. With a subject, use for ... to or the past: It's time for us to go = It's time we went.",
        "Sans sujet, on emploie to + verbe : It's time to go. Avec un sujet : for ... to ou le prétérit : It's time for us to go = It's time we went."),
    "would_rather_form": L(
        "I'd rather (= I would rather) + base verb, with no to: I'd rather stay in. I'd rather not say. For the past: I'd rather have stayed.",
        "I'd rather (= I would rather) + base verbale, sans to : I'd rather stay in. I'd rather not say. Au passé : I'd rather have stayed."),
    "would_rather_you": L(
        "When the other person does the action, use I'd rather + subject + PAST: I'd rather you didn't smoke here. I'd rather you came tomorrow (meaning now or future).",
        "Quand c'est l'autre personne qui agit : I'd rather + sujet + PRÉTÉRIT : I'd rather you didn't smoke here. I'd rather you came tomorrow (sens présent ou futur)."),
    "prefer_rather": L(
        "Would rather ... than + base verb (I'd rather walk than take the bus). Prefer + noun / -ing + to (I prefer walking to driving), or would prefer to + verb (I'd prefer to walk).",
        "Would rather ... than + base verbale (I'd rather walk than take the bus). Prefer + nom / -ing + to (I prefer walking to driving), ou would prefer to + verbe (I'd prefer to walk)."),
    "as_if_tense": L(
        "As if / as though + present when it's probably true (It looks as if it's going to rain). + past when it's unreal (He talks as if he owned the place, but he doesn't). + past perfect for an unreal past (She looked as if she had seen a ghost).",
        "As if / as though + présent si c'est sans doute vrai (It looks as if it's going to rain). + prétérit si c'est irréel (He talks as if he owned the place, ce qui n'est pas le cas). + past perfect pour un passé irréel (She looked as if she had seen a ghost)."),
    "as_if_like": L(
        "Like + clause (It looks like it's going to rain) is common in speech, but write as if / as though. Like + noun is fine: He swims like a fish.",
        "Like + proposition (It looks like it's going to rain) est courant à l'oral, mais à l'écrit on préfère as if / as though. Like + nom est correct : He swims like a fish."),
    "suppose_past": L(
        "Suppose / Supposing / What if / Imagine + past for an imaginary situation (What if you lost your job?) and + present for a real possibility (What if it rains?). Past perfect for the past: What if we had missed the train?",
        "Suppose / Supposing / What if / Imagine + prétérit pour une situation imaginaire (What if you lost your job?), + présent pour une vraie possibilité (What if it rains?). Past perfect pour le passé : What if we had missed the train?"),
    "subjunctive_base": L(
        "After suggest, recommend, insist, demand, propose + that, formal English uses the base verb for every person: We suggest that he take a break. They insisted that she be present. No -s, and be (not is / was).",
        "Après suggest, recommend, insist, demand, propose + that, l'anglais soutenu emploie la base verbale pour toutes les personnes : We suggest that he take a break. They insisted that she be present. Pas de -s, et be (pas is / was)."),
    "subjunctive_should": L(
        "British English often uses should + base verb instead: We suggest that he should take a break. You can also avoid the structure: We suggest taking a break. Not 'suggest him to take'.",
        "L'anglais britannique emploie souvent should + base verbale : We suggest that he should take a break. On peut aussi éviter la structure : We suggest taking a break. Pas « suggest him to take »."),
    "subjunctive_negative": L(
        "The negative subjunctive is not + base verb, with no do: We recommend that he not travel alone. It is essential that the data not be shared.",
        "Le subjonctif négatif est not + base verbale, sans do : We recommend that he not travel alone. It is essential that the data not be shared."),
    "essential_that": L(
        "It is essential / vital / important / necessary that + subject + base verb (or should + verb): It is essential that every employee attend. Also after nouns: the recommendation that he resign.",
        "It is essential / vital / important / necessary that + sujet + base verbale (ou should + verbe) : It is essential that every employee attend. Aussi après des noms : the recommendation that he resign."),
    "fixed_subjunctive": L(
        "A few fixed expressions keep the old subjunctive: Long live..., God bless..., Be that as it may (= even so), Come what may (= whatever happens), If need be (= if necessary), So be it.",
        "Quelques expressions figées gardent l'ancien subjonctif : Long live..., God bless..., Be that as it may (= quoi qu'il en soit), Come what may (= quoi qu'il arrive), If need be (= si nécessaire), So be it."),
    "hope_wish": L(
        "Hope = something possible: I hope you pass (present or will). Wish = something unreal or unlikely: I wish I had more time (past). Would rather = a preference, It's time = something should already happen.",
        "Hope = quelque chose de possible : I hope you pass (présent ou will). Wish = quelque chose d'irréel ou d'improbable : I wish I had more time (prétérit). Would rather = une préférence, It's time = quelque chose aurait déjà dû arriver."),
    "french_subjonctif": L(
        "French uses the subjunctive much more: il faut que tu partes = you have to leave (not 'it is necessary that you leave' in normal speech); je veux que tu viennes = I want you to come (not 'I want that you come').",
        "Le français emploie bien plus le subjonctif : il faut que tu partes = you have to leave (et non « it is necessary that you leave » à l'oral) ; je veux que tu viennes = I want you to come (et non « I want that you come »)."),
}
