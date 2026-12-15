"""Mistake library for the linking words content bank."""
from common import L

MISTAKES = {
    "wrong_linker": L(
        "Ask what the link means: contrast (but, although, however), cause (because, because of), result (so, therefore), purpose (to, so that), addition (and, also, as well as), condition (if, unless, in case) or sequence (first, then, finally).",
        "Demandez-vous quel est le sens du lien : opposition (but, although, however), cause (because, because of), conséquence (so, therefore), but (to, so that), ajout (and, also, as well as), condition (if, unless, in case) ou succession (first, then, finally)."),
    "although_but": L(
        "Use although OR but, not both: Although she was tired, she finished the report. / She was tired, but she finished the report. (Not 'Although ..., but ...'.)",
        "On emploie although OU but, pas les deux : Although she was tired, she finished the report. / She was tired, but she finished the report. (Pas « Although ..., but ... ».)"),
    "even_though_if": L(
        "Even though = although, stronger, for a fact (Even though I've lived here for years, I still get lost). Even if = for a possibility (Even if it rains, we'll go).",
        "Even though = although, en plus fort, pour un fait réel (Even though I've lived here for years, I still get lost). Even if = pour une hypothèse (Even if it rains, we'll go : même s'il pleut)."),
    "despite_noun": L(
        "Despite and in spite of are followed by a noun or -ing, not by subject + verb: despite the rain, despite having experience. With a clause, use although: although it was raining (or despite the fact that it was raining).",
        "Despite et in spite of sont suivis d'un nom ou de -ing, pas de sujet + verbe : despite the rain, despite having experience. Avec une proposition, on emploie although : although it was raining (ou despite the fact that it was raining)."),
    "however_punct": L(
        "However starts a new sentence (or follows a semicolon) and takes a comma: The hotel was expensive. However, the service was excellent. It can't join two clauses like but or although.",
        "However commence une nouvelle phrase (ou suit un point-virgule) et prend une virgule : The hotel was expensive. However, the service was excellent. Il ne relie pas deux propositions comme but ou although."),
    "whereas_contrast": L(
        "Whereas (and while) compare two different facts side by side: My sister loves cities, whereas I prefer the countryside. For a surprising result, use although; for a new sentence, nevertheless or however.",
        "Whereas (et while) mettent en parallèle deux faits différents : My sister loves cities, whereas I prefer the countryside. Pour un résultat inattendu, on emploie although ; en début de phrase, nevertheless ou however."),
    "on_the_contrary": L(
        "On the other hand = another side of the same question (The job is well paid. On the other hand, the hours are long). On the contrary = 'no, the opposite is true', after a negative idea (He isn't shy. On the contrary, ...).",
        "On the other hand = un autre aspect de la question (The job is well paid. On the other hand, the hours are long). On the contrary = « au contraire », pour corriger une idée négative (He isn't shy. On the contrary, ...)."),
    "because_of": L(
        "Because + subject + verb (because it was raining). Because of / due to + a noun (because of the rain, due to a technical problem). Not 'because of it was raining'.",
        "Because + sujet + verbe (because it was raining). Because of / due to + un nom (because of the rain, due to a technical problem). Pas « because of it was raining »."),
    "so_therefore": L(
        "Because introduces the cause, so the result: I was ill, so I stayed at home. Therefore and as a result are more formal and usually start a new sentence or follow a semicolon.",
        "Because introduit la cause, so la conséquence : I was ill, so I stayed at home. Therefore et as a result sont plus soutenus et commencent en général une nouvelle phrase ou suivent un point-virgule."),
    "so_that_purpose": L(
        "Purpose: to / in order to + base verb (I'm saving to buy a car), or so that + subject + verb, often with can / will (I'll send it now so that you can read it). So that is purpose, not result.",
        "Le but : to / in order to + base verbale (I'm saving to buy a car), ou so that + sujet + verbe, souvent avec can / will (I'll send it now so that you can read it). So that exprime le but, pas la conséquence."),
    "so_such": L(
        "So + adjective / adverb (so noisy, so quickly). Such + (a) + adjective + noun (such a good film, such nice people). Both can be followed by that: It was so noisy that I couldn't sleep.",
        "So + adjectif / adverbe (so noisy, so quickly). Such + (a) + adjectif + nom (such a good film, such nice people). Les deux peuvent être suivis de that : It was so noisy that I couldn't sleep."),
    "also_position": L(
        "Also goes before the main verb and after be: She also speaks German. I'm also tired. Too and as well go at the end: I like coffee too. In negatives, use either at the end: I don't like tea either.",
        "Also se place devant le verbe principal et après be : She also speaks German. I'm also tired. Too et as well se placent en fin de phrase : I like coffee too. À la forme négative, on emploie either en fin de phrase : I don't like tea either."),
    "as_well_as": L(
        "As well as and in addition to are followed by a noun or -ing: As well as being cheaper, it's faster. In addition to the salary, ... (not 'in addition of').",
        "As well as et in addition to sont suivis d'un nom ou de -ing : As well as being cheaper, it's faster. In addition to the salary, ... (et non « in addition of »)."),
    "moreover_formal": L(
        "Moreover, furthermore and in addition add a further point in formal writing, at the start of a sentence with a comma. They don't show contrast (that's however).",
        "Moreover, furthermore et in addition ajoutent un argument dans un écrit soutenu, en début de phrase avec une virgule. Ils n'expriment pas l'opposition (c'est le rôle de however)."),
    "unless_form": L(
        "Unless = if ... not, so don't add another not: Unless you hurry = If you don't hurry. As long as = only if (You can borrow it as long as you're careful). Otherwise = if not, at the start of a new clause.",
        "Unless = if ... not : n'ajoutez pas de deuxième not. Unless you hurry = If you don't hurry. As long as = à condition que (You can borrow it as long as you're careful). Otherwise = sinon, en tête de proposition."),
    "in_case": L(
        "In case = because it might happen, as a precaution: Take an umbrella in case it rains (take it now, whatever happens). If = only when it happens. In case of + noun is formal, on signs: in case of fire.",
        "In case = au cas où, par précaution : Take an umbrella in case it rains (on le prend maintenant, quoi qu'il arrive). If = seulement si cela arrive. In case of + nom est soutenu, sur les panneaux : in case of fire."),
    "future_after_when": L(
        "After when, as soon as, before, after, until, unless, if and in case, use the present (or present perfect) for the future, not will: I'll call you as soon as I arrive. When I've finished, I'll send it.",
        "Après when, as soon as, before, after, until, unless, if et in case, on emploie le présent (ou le present perfect) pour parler du futur, pas will : I'll call you as soon as I arrive. When I've finished, I'll send it."),
    "at_last_finally": L(
        "First / firstly = the first step. At first = in the beginning, before a change (At first I didn't like it, but...). Finally / in the end / eventually = after a long time. Lastly = the last item in a list. At the end (of) = at the last point of something.",
        "First / firstly = la première étape. At first = au début, avant un changement (At first I didn't like it, but...). Finally / in the end / eventually = finalement, après longtemps. Lastly = le dernier point d'une liste. At the end (of) = à la fin de quelque chose."),
    "examples": L(
        "For example / for instance can start a sentence: For example, you can cook at home. Such as and like come before a list of nouns, inside the sentence: fruit such as apples and pears.",
        "For example / for instance peuvent commencer une phrase : For example, you can cook at home. Such as et like précèdent une liste de noms, à l'intérieur de la phrase : fruit such as apples and pears."),
    "false_friends": L(
        "False friends: actually = in fact (actuellement = currently, at the moment). Eventually = in the end (éventuellement = possibly, maybe). Finally = at last.",
        "Faux amis : actually = en fait (actuellement = currently, at the moment). Eventually = finalement (éventuellement = possibly, maybe). Finally = enfin."),
    "french_malgre": L(
        "Malgré = despite or in spite of, with no of after despite: despite the traffic (not 'despite of'). Bien que / même si + fact = although / even though.",
        "Malgré = despite ou in spite of, sans of après despite : despite the traffic (et non « despite of »). Bien que / même si + fait réel = although / even though."),
    "french_pour": L(
        "Pour + infinitive = to + base verb (I called to ask), never 'for to' or 'for + verb'. Pour que = so that (so that you can read it).",
        "Pour + infinitif = to + base verbale (I called to ask), jamais « for to » ni « for + verbe ». Pour que = so that (so that you can read it)."),
}
