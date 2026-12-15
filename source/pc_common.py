"""Mistake library for the participle clauses and ellipsis content bank."""
from common import L

MISTAKES = {
    "wrong_participle": L(
        "Check the form: -ing for an active action at the same time, Having + past participle for an earlier action, past participle for a passive meaning. For short answers, repeat only the auxiliary or use so / not.",
        "Vérifiez la forme : -ing pour une action active simultanée, Having + participe passé pour une action antérieure, participe passé pour un sens passif. Pour les réponses courtes, on reprend seulement l'auxiliaire ou on emploie so / not."),
    "dangling_participle": L(
        "The subject of the participle clause must be the subject of the main clause: Walking home, I saw an accident (I was walking). Not 'Walking home, an accident happened' (the accident wasn't walking).",
        "Le sujet de la participiale doit être celui de la principale : Walking home, I saw an accident (c'est moi qui marchais). Pas « Walking home, an accident happened » (l'accident ne marchait pas)."),
    "ing_vs_ed": L(
        "-ing = active (the subject does it): Feeling tired, she went to bed. Past participle = passive (the subject receives it): Built in 1900, the house needs repairs.",
        "-ing = actif (le sujet fait l'action) : Feeling tired, she went to bed. Participe passé = passif (le sujet subit l'action) : Built in 1900, the house needs repairs."),
    "having_pp": L(
        "Having + past participle shows that one action finished before the other: Having finished the report, she went home. Not 'Having finish' or 'Have finished'.",
        "Having + participe passé indique qu'une action est terminée avant l'autre : Having finished the report, she went home. Pas « Having finish » ni « Have finished »."),
    "not_position": L(
        "Put not before the participle: Not knowing the way, we took a taxi. Not having seen the film, I couldn't comment. Never 'Don't knowing' or 'Knowing not'.",
        "Not se place devant le participe : Not knowing the way, we took a taxi. Not having seen the film, I couldn't comment. Jamais « Don't knowing » ni « Knowing not »."),
    "conjunction_participle": L(
        "After when, while, before, after, since, once, if, unless you can use a participle: While waiting, When asked, Once finished, After leaving. After a preposition (after, before, on, by) use -ing, never a past form: After leaving (not 'After left').",
        "Après when, while, before, after, since, once, if, unless, on peut employer un participe : While waiting, When asked, Once finished, After leaving. Après une préposition (after, before, on, by), on emploie -ing, jamais un passé : After leaving (et non « After left »)."),
    "so_not": L(
        "To avoid repeating a whole clause after think, hope, expect, suppose, guess, be afraid: I think so / I hope so. Negative: I hope not, I'm afraid not, I don't think so. Not 'I think it' or 'I hope no'.",
        "Pour éviter de répéter toute une proposition après think, hope, expect, suppose, guess, be afraid : I think so / I hope so. Négation : I hope not, I'm afraid not, I don't think so. Pas « I think it » ni « I hope no »."),
    "dont_think_so": L(
        "With think, believe, expect, the natural negative is I don't think so (I think not is formal). With hope and be afraid, use not: I hope not, I'm afraid not (not 'I don't hope so').",
        "Avec think, believe, expect, la négation naturelle est I don't think so (I think not est soutenu). Avec hope et be afraid, on emploie not : I hope not, I'm afraid not (et non « I don't hope so »)."),
    "aux_ellipsis": L(
        "To avoid repetition, keep only the auxiliary or modal: I can't swim, but my sister can. Have you finished? Yes, I have. If there's no auxiliary, use do / does / did: She likes jazz and so do I. He said he'd call, and he did.",
        "Pour éviter de répéter, on garde seulement l'auxiliaire ou le modal : I can't swim, but my sister can. Have you finished? Yes, I have. S'il n'y a pas d'auxiliaire, on emploie do / does / did : She likes jazz and so do I. He said he'd call, and he did."),
    "to_ellipsis": L(
        "You can drop the verb after to, but keep to: Would you like to come? I'd love to. I didn't want to, but I had to. Not 'I'd love' alone.",
        "On peut supprimer le verbe après to, mais on garde to : Would you like to come? I'd love to. I didn't want to, but I had to. Pas « I'd love » tout seul."),
    "do_so": L(
        "Do so (formal) or do that / do it replace a verb phrase: He was asked to leave, and he did so. Do the same = copy someone: I booked early and you should do the same.",
        "Do so (soutenu) ou do that / do it remplacent un groupe verbal : He was asked to leave, and he did so. Do the same = faire pareil : I booked early and you should do the same."),
    "informal_ellipsis": L(
        "In casual speech, the subject and auxiliary are often dropped: (Do you) Want a coffee? (It) Sounds good. (I) Told you so. Don't do this in formal writing.",
        "À l'oral familier, on supprime souvent le sujet et l'auxiliaire : (Do you) Want a coffee? (It) Sounds good. (I) Told you so. À éviter à l'écrit soutenu."),
    "coordination_ellipsis": L(
        "With and / but / or, you can leave out a repeated subject or auxiliary: She came in and sat down. I've read the report and sent my comments. Don't drop it if the subject changes.",
        "Avec and / but / or, on peut supprimer un sujet ou un auxiliaire répété : She came in and sat down. I've read the report and sent my comments. On ne le supprime pas si le sujet change."),
    "french_le": L(
        "French le / oui / non become so / not or an auxiliary: Je pense que oui = I think so. Je l'espère = I hope so. Je crois que non = I don't think so. Oui, je peux = Yes, I can. Je veux bien = I'd like to.",
        "Le / oui / non français deviennent so / not ou un auxiliaire : Je pense que oui = I think so. Je l'espère = I hope so. Je crois que non = I don't think so. Oui, je peux = Yes, I can. Je veux bien = I'd like to."),
}
