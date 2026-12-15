"""Mistake library for the relative clauses content bank."""
from common import L

MISTAKES = {
    "wrong_relative": L(
        "Check which word the clause describes: a person (who / that), a thing (which / that), a place (where), a time (when), something belonging to someone (whose), or a whole idea (which, with a comma).",
        "Regardez ce que la relative décrit : une personne (who / that), une chose (which / that), un lieu (where), un moment (when), une possession (whose), ou toute une idée (which, après une virgule)."),
    "who_for_people": L(
        "Use who (or that) for people, not which: the colleague who helped me, the people who live here.",
        "On emploie who (ou that) pour les personnes, pas which : the colleague who helped me, the people who live here."),
    "which_for_things": L(
        "Use which (or that) for things and animals, not who: the train which goes to Lyon, the report that I wrote.",
        "On emploie which (ou that) pour les choses et les animaux, pas who : the train which goes to Lyon, the report that I wrote."),
    "what_for_that": L(
        "What can't follow a noun or everything / all / something. Use that or which: the film that we saw, everything that happened, all (that) I know (not 'the film what', 'everything what').",
        "What ne peut pas suivre un nom ni everything / all / something. On emploie that ou which : the film that we saw, everything that happened, all (that) I know (et non « the film what », « everything what »)."),
    "what_thing_that": L(
        "What means 'the thing that' and has no noun before it: What I need is time. I don't know what you mean. That and which always need a noun before them.",
        "What signifie « ce que / ce qui » et n'a pas de nom devant lui : What I need is time. I don't know what you mean. That et which ont toujours besoin d'un nom devant eux."),
    "resumptive_pronoun": L(
        "The relative pronoun replaces he, she, it or them, so don't repeat them: the man who I met (not 'who I met him'), a friend who lives in Rome (not 'who she lives').",
        "Le pronom relatif remplace he, she, it ou them : ne les répétez pas. The man who I met (et non « who I met him »), a friend who lives in Rome (et non « who she lives »)."),
    "omit_rule": L(
        "You can leave out who / which / that only when a new subject follows it (it is the object): the laptop (that) I bought. When the pronoun is the subject, keep it: the woman who lives upstairs (not 'the woman lives upstairs').",
        "On peut omettre who / which / that seulement quand un nouveau sujet suit (le pronom est complément) : the laptop (that) I bought. Quand le pronom est sujet, on le garde : the woman who lives upstairs (et non « the woman lives upstairs »)."),
    "whose_form": L(
        "For possession, use whose + noun: the man whose car was stolen. Not 'who's' (= who is), not 'who his', not 'which'. Whose works for people and things: a company whose profits fell.",
        "Pour la possession, on emploie whose + nom : the man whose car was stolen. Pas « who's » (= who is), pas « who his », pas « which ». Whose s'emploie pour les personnes et les choses : a company whose profits fell."),
    "where_which": L(
        "Where already contains the preposition (= in which, at which): the town where I grew up (not 'where I grew up in'). With which or that, keep the preposition: the town (that) I grew up in, the town in which I grew up.",
        "Where contient déjà la préposition (= in which, at which) : the town where I grew up (et non « where I grew up in »). Avec which ou that, on garde la préposition : the town (that) I grew up in, the town in which I grew up."),
    "when_time": L(
        "For a time, use when (or that, or nothing), not where: the day when we met, the year (that) I was born.",
        "Pour un moment, on emploie when (ou that, ou rien), pas where : the day when we met, the year (that) I was born."),
    "why_reason": L(
        "After the reason, use why, that or nothing: That's the reason (why) I left. Not 'the reason because'.",
        "Après the reason, on emploie why, that ou rien : That's the reason (why) I left. Et non « the reason because »."),
    "that_non_defining": L(
        "Don't use that in a clause between commas (extra information). Use who for people and which for things: My sister, who lives in Canada,... Paris, which is the capital,...",
        "On n'emploie pas that dans une relative entre virgules (information en plus). On emploie who pour les personnes et which pour les choses : My sister, who lives in Canada,... Paris, which is the capital,..."),
    "commas_non_defining": L(
        "Commas show extra information about something already clear: My father, who is 70, still runs (I have one father). With no commas, the clause tells you which one: The colleague who helped me has left (one of several colleagues).",
        "Les virgules signalent une information en plus sur quelque chose de déjà identifié : My father, who is 70, still runs (je n'ai qu'un père). Sans virgules, la relative dit de qui ou de quoi il s'agit : The colleague who helped me has left (un collègue parmi d'autres)."),
    "relative_preposition": L(
        "Keep the preposition the verb needs (talk to, work for, rely on). Put it at the end (the company I work for) or, more formally, before whom / which (the company for which I work). Never before that or who. Don't add one the verb doesn't take: the meeting (that) we attended.",
        "Gardez la préposition dont le verbe a besoin (talk to, work for, rely on). On la met à la fin (the company I work for) ou, dans un style soutenu, devant whom / which (the company for which I work). Jamais devant that ou who. N'en ajoutez pas si le verbe n'en prend pas : the meeting (that) we attended."),
    "sentence_which": L(
        "To comment on a whole sentence, use a comma + which: He didn't call back, which was annoying. Not what, that or it.",
        "Pour commenter toute une phrase, on emploie virgule + which : He didn't call back, which was annoying. Et non what, that ou it."),
    "quantifier_whom": L(
        "After some of, all of, most of, none of, neither of, both of, use whom for people and which for things: ten candidates, three of whom had no experience. Using 'of them' makes two sentences joined by a comma, which is wrong.",
        "Après some of, all of, most of, none of, neither of, both of, on emploie whom pour les personnes et which pour les choses : ten candidates, three of whom had no experience. Avec « of them », on obtient deux phrases collées par une virgule, ce qui est faux."),
    "participle_clause": L(
        "A relative clause can be shortened with -ing (active: the woman sitting there = who is sitting there) or a past participle (passive: the car parked outside = that is parked outside). Drop both the pronoun and be. After the first, the last, the only, use to + verb: the first person to notice.",
        "Une relative peut être raccourcie avec -ing (actif : the woman sitting there = who is sitting there) ou un participe passé (passif : the car parked outside = that is parked outside). On supprime le pronom et be. Après the first, the last, the only, on emploie to + verbe : the first person to notice."),
    "participle_active_passive": L(
        "Choose the participle by meaning: -ing if the noun does the action (passengers travelling to Paris), the past participle if something is done to it (documents signed yesterday).",
        "Choisissez le participe selon le sens : -ing si le nom fait l'action (passengers travelling to Paris), le participe passé si l'action est subie (documents signed yesterday)."),
    "french_qui": L(
        "French qui is not always who. Qui for a thing is which or that: Le livre qui est sur la table = The book that / which is on the table. Who is only for people.",
        "Le « qui » français ne se traduit pas toujours par who. Pour une chose, qui = which ou that : Le livre qui est sur la table = The book that / which is on the table. Who s'emploie seulement pour les personnes."),
    "french_dont": L(
        "French dont has no single English word. For possession, use whose (la collègue dont le fils = the colleague whose son). Otherwise use the verb's own preposition: le sujet dont je parlais = the subject (that) I was talking about.",
        "« Dont » n'a pas d'équivalent unique en anglais. Pour la possession, on emploie whose (la collègue dont le fils = the colleague whose son). Sinon, on reprend la préposition du verbe : le sujet dont je parlais = the subject (that) I was talking about."),
    "french_ce_qui": L(
        "Ce qui / ce que at the start of a sentence or after a verb = what: Ce qui m'inquiète = What worries me. Je ne sais pas ce que tu veux = I don't know what you want. After a whole sentence, it becomes which: ..., ce qui était agaçant = ..., which was annoying.",
        "Ce qui / ce que en début de phrase ou après un verbe = what : Ce qui m'inquiète = What worries me. Je ne sais pas ce que tu veux = I don't know what you want. Après une phrase entière, on emploie which : ..., ce qui était agaçant = ..., which was annoying."),
}
