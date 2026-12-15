"""Mistake library for the adjectives and adverbs content bank."""
from common import L

MISTAKES = {
    "wrong_modifier": L(
        "Ask what the word describes: a noun (adjective: a careful driver) or a verb, an adjective or a whole sentence (adverb: she drives carefully). Then check its place in the sentence.",
        "Demandez-vous ce que le mot décrit : un nom (adjectif : a careful driver) ou un verbe, un adjectif, une phrase entière (adverbe : she drives carefully). Vérifiez ensuite sa place dans la phrase."),
    "adj_plural": L(
        "English adjectives never change: no -s for plurals and no feminine form. Two big houses, three important meetings (not 'importants').",
        "Les adjectifs anglais sont invariables : pas de -s au pluriel ni de féminin. Two big houses, three important meetings (et non « importants »)."),
    "adj_before_noun": L(
        "The adjective goes BEFORE the noun: a red car, an interesting job, a French company. Not 'a car red'.",
        "L'adjectif se place AVANT le nom : a red car, an interesting job, a French company. Pas « a car red »."),
    "linking_verb_adj": L(
        "After be, look, seem, feel, sound, smell, taste, become and get, use an ADJECTIVE, because it describes the subject: You look tired. It sounds good. The soup tastes delicious (not 'tastes deliciously').",
        "Après be, look, seem, feel, sound, smell, taste, become et get, on emploie un ADJECTIF, car il décrit le sujet : You look tired. It sounds good. The soup tastes delicious (et non « deliciously »)."),
    "adj_order": L(
        "Usual order: opinion, size, age, shape, colour, origin, material, purpose + noun: a lovely big old house, a small black leather bag, a new Italian coffee machine. Two or three adjectives is plenty.",
        "Ordre habituel : opinion, taille, âge, forme, couleur, origine, matière, usage + nom : a lovely big old house, a small black leather bag, a new Italian coffee machine. Deux ou trois adjectifs suffisent."),
    "ed_ing": L(
        "-ed = how a person feels (I'm bored, interested, tired). -ing = what causes the feeling (The film is boring, interesting, tiring). I'm boring = other people find me boring!",
        "-ed = ce que ressent une personne (I'm bored, interested, tired). -ing = ce qui provoque ce sentiment (The film is boring, interesting, tiring). I'm boring = je suis ennuyeux !"),
    "adj_preposition": L(
        "Many adjectives take a fixed preposition: afraid of, proud of, keen on, responsible for, famous for, worried about, excited about, married to, similar to, different from / to. Learn them as a block.",
        "Beaucoup d'adjectifs se construisent avec une préposition fixe : afraid of, proud of, keen on, responsible for, famous for, worried about, excited about, married to, similar to, different from / to. Apprenez-les en bloc."),
    "good_at": L(
        "Good at / bad at / better at + noun or -ing (bon en, doué pour): She's good at maths. I'm bad at remembering names. Not 'good in'.",
        "Good at / bad at / better at + nom ou -ing (bon en, doué pour) : She's good at maths. I'm bad at remembering names. Pas « good in »."),
    "interested_in": L(
        "Interested in + noun or -ing: I'm interested in history. Are you interested in joining us? (Not 'interested by' or 'interested to' for a topic.)",
        "Interested in + nom ou -ing : I'm interested in history. Are you interested in joining us? (Pas « interested by » ni « interested to » pour un sujet.)"),
    "adverb_ly": L(
        "To describe HOW someone does something, use an adverb, usually adjective + -ly: careful → carefully, quick → quickly, easy → easily. She drives carefully (not 'careful').",
        "Pour dire COMMENT on fait quelque chose, on emploie un adverbe, en général adjectif + -ly : careful → carefully, quick → quickly, easy → easily. She drives carefully (et non « careful »)."),
    "good_well": L(
        "Good is an adjective (a good job, it looks good). Well is the adverb (You did it well) and also means 'in good health' (I'm well, thanks).",
        "Good est un adjectif (a good job, it looks good). Well est l'adverbe (You did it well) et veut aussi dire « en bonne santé » (I'm well, thanks)."),
    "irregular_adverb": L(
        "Some adverbs have the same form as the adjective: fast, hard, late, early, straight, daily. He works hard. The train arrived late. Fastly does not exist.",
        "Certains adverbes ont la même forme que l'adjectif : fast, hard, late, early, straight, daily. He works hard. The train arrived late. « Fastly » n'existe pas."),
    "hard_hardly": L(
        "Hardly = almost not (I can hardly hear you), lately = recently (Have you seen him lately?), nearly = almost. They are NOT the adverbs of hard, late and near.",
        "Hardly = à peine, presque pas (I can hardly hear you), lately = récemment (Have you seen him lately?), nearly = presque. Ce ne sont PAS les adverbes de hard, late et near."),
    "friendly_adj": L(
        "Friendly, lovely, lonely, silly, likely, costly end in -ly but are ADJECTIVES. There is no adverb: use 'in a friendly way': She spoke to me in a friendly way.",
        "Friendly, lovely, lonely, silly, likely, costly finissent par -ly mais sont des ADJECTIFS. Ils n'ont pas d'adverbe : on dit « in a friendly way » : She spoke to me in a friendly way."),
    "frequency_position": L(
        "Always, usually, often, sometimes, rarely, never go BEFORE the main verb but AFTER be: I often work late. She is always on time. With an auxiliary: I have never been there.",
        "Always, usually, often, sometimes, rarely, never se placent AVANT le verbe principal mais APRÈS be : I often work late. She is always on time. Avec un auxiliaire : I have never been there."),
    "manner_position": L(
        "Don't put an adverb between the verb and its object: I speak English well (not 'I speak well English'). She read the report carefully. Manner adverbs usually go at the end.",
        "On ne place pas d'adverbe entre le verbe et son complément : I speak English well (et non « I speak well English »). She read the report carefully. Les adverbes de manière vont en général à la fin."),
    "already_yet_still": L(
        "Already = sooner than expected (positive, before the main verb): I've already finished. Yet = up to now, in questions and negatives, at the end: Have you finished yet? I haven't finished yet. Still = continuing: I'm still working.",
        "Already = déjà (affirmatif, avant le verbe principal) : I've already finished. Yet = déjà / encore, dans les questions et négations, en fin de phrase : Have you finished yet? I haven't finished yet. Still = toujours, encore : I'm still working."),
    "too_enough": L(
        "Too goes BEFORE an adjective (too expensive). Enough goes AFTER an adjective or adverb (old enough, fast enough) but BEFORE a noun (enough money). Too / enough + to + verb: too tired to drive.",
        "Too se place AVANT l'adjectif (too expensive). Enough se place APRÈS l'adjectif ou l'adverbe (old enough, fast enough) mais AVANT le nom (enough money). Too / enough + to + verbe : too tired to drive."),
    "too_very": L(
        "Very = a lot (It's very hot, but I like it). Too = more than is good or possible, a problem (It's too hot to work). Not 'too' just for emphasis.",
        "Very = très (It's very hot, but I like it). Too = trop, plus que nécessaire, c'est un problème (It's too hot to work). Ne pas employer too pour dire simplement « très »."),
    "extreme_adj": L(
        "Extreme adjectives (freezing, boiling, huge, tiny, exhausted, delighted, fantastic, terrible) already mean 'very': use absolutely or really, not very. Absolutely freezing, really exhausted (not 'very exhausted').",
        "Les adjectifs « extrêmes » (freezing, boiling, huge, tiny, exhausted, delighted, fantastic, terrible) signifient déjà « très » : on emploie absolutely ou really, pas very. Absolutely freezing, really exhausted (et non « very exhausted »)."),
    "quite_rather": L(
        "Quite and fairly = moderately (assez): The film was quite good. Rather = more than expected, often negative: It's rather expensive. Quite + extreme adjective = completely: You're quite right. A quite / quite a: It's quite a long way.",
        "Quite et fairly = assez, moyennement : The film was quite good. Rather = plus que prévu, souvent négatif : It's rather expensive. Quite + adjectif extrême = complètement : You're quite right. Ordre : It's quite a long way."),
    "french_assez": L(
        "Assez has two meanings: 'moderately' = quite / fairly (quite good) and 'sufficiently' = enough, after the adjective (good enough). C'est assez = That's enough.",
        "Assez a deux sens : « moyennement » = quite / fairly (quite good) et « suffisamment » = enough, après l'adjectif (good enough). C'est assez = That's enough."),
}
