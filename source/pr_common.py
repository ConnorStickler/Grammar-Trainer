"""Mistake library for the pronouns and possessives content bank."""
from common import L

MISTAKES = {
    "wrong_pronoun": L(
        "Ask what the word does: subject before the verb (I, he, they), object after a verb or preposition (me, him, them), owner before a noun (my, his) or alone (mine, his), or the same person as the subject (myself).",
        "Demandez-vous quel rôle joue le mot : sujet devant le verbe (I, he, they), complément après un verbe ou une préposition (me, him, them), possesseur devant un nom (my, his) ou seul (mine, his), ou même personne que le sujet (myself)."),
    "subject_object": L(
        "Subject pronouns go before the verb: I, you, he, she, it, we, they. Object pronouns go after a verb: me, you, him, her, it, us, them. Tom and I went (not 'Tom and me went'); she called him and me.",
        "Les pronoms sujets se placent devant le verbe : I, you, he, she, it, we, they. Les pronoms compléments se placent après le verbe : me, you, him, her, it, us, them. Tom and I went (et non « Tom and me went ») ; she called him and me."),
    "object_after_prep": L(
        "After a preposition (between, for, with, to, like, except), use the object form: between you and me, for him and me, people like us. Not 'between you and I'.",
        "Après une préposition (between, for, with, to, like, except), on emploie la forme complément : between you and me, for him and me, people like us. Pas « between you and I »."),
    "dummy_it": L(
        "English sentences need a subject. For weather, time, distance and 'it' + adjective, use it: It's raining. It's late. It's important to rest. Not 'Is raining'.",
        "En anglais, une phrase a toujours un sujet. Pour la météo, l'heure, la distance et it + adjectif, on emploie it : It's raining. It's late. It's important to rest. Pas « Is raining »."),
    "french_cest": L(
        "C'est is not always it's. For a person: he's / she's (She's a doctor) or this is (This is my brother). For a thing you point to: this is / that's. For a general comment: it's (It's difficult).",
        "C'est ne se traduit pas toujours par it's. Pour une personne : he's / she's (She's a doctor) ou this is (This is my brother). Pour une chose montrée : this is / that's. Pour un commentaire général : it's (It's difficult)."),
    "its_its": L(
        "Its (no apostrophe) = belonging to it: The company changed its name. It's = it is or it has: It's late. It's been a long day.",
        "Its (sans apostrophe) = son / sa / ses pour une chose ou un animal : The company changed its name. It's = it is ou it has : It's late. It's been a long day."),
    "french_son_sa": L(
        "His / her depend on the OWNER, not on the thing: Marie and her brother (she owns), Paul and his car. French son / sa agree with the noun; English doesn't.",
        "His / her dépendent du POSSESSEUR, pas de l'objet : Marie and her brother (c'est à elle), Paul and his car. Le français accorde son / sa avec le nom ; l'anglais, non."),
    "possessive_pronoun": L(
        "Before a noun: my, your, his, her, its, our, their. Alone, with no noun: mine, yours, his, hers, ours, theirs. This bag is mine (not 'the mine' or 'my'). A friend of mine.",
        "Devant un nom : my, your, his, her, its, our, their. Seul, sans nom : mine, yours, his, hers, ours, theirs. This bag is mine (et non « the mine » ou « my »). A friend of mine = un de mes amis."),
    "possessive_s": L(
        "For people and animals, use 's: my brother's car, Anna's idea. Plural in -s: just add ': my parents' house. Irregular plural: the children's room. The ... of ... is for things: the end of the film.",
        "Pour les personnes et les animaux, on emploie 's : my brother's car, Anna's idea. Pluriel en -s : on ajoute seulement ' : my parents' house. Pluriel irrégulier : the children's room. The ... of ... sert pour les choses : the end of the film."),
    "whose_who_s": L(
        "Whose asks about the owner: Whose phone is this? Who's = who is / who has: Who's calling?",
        "Whose sert à demander le possesseur : Whose phone is this? (À qui est ce téléphone ?) Who's = who is / who has : Who's calling?"),
    "reflexive_form": L(
        "Reflexive pronouns: myself, yourself, himself, herself, itself, ourselves, yourselves, themselves. Not 'hisself' or 'theirselves'. Plural -selves.",
        "Pronoms réfléchis : myself, yourself, himself, herself, itself, ourselves, yourselves, themselves. Pas « hisself » ni « theirselves ». Au pluriel : -selves."),
    "french_reflexive": L(
        "Many French pronominal verbs are NOT reflexive in English: get up (se lever), relax (se détendre), remember (se souvenir), feel (se sentir), meet (se rencontrer), worry (s'inquiéter). Use myself, etc. only when the action really goes back to the subject: I cut myself.",
        "Beaucoup de verbes pronominaux français ne sont PAS réfléchis en anglais : get up (se lever), relax (se détendre), remember (se souvenir), feel (se sentir), meet (se rencontrer), worry (s'inquiéter). On n'emploie myself, etc. que si l'action revient vraiment sur le sujet : I cut myself."),
    "each_other": L(
        "Each other = one to the other (They help each other: A helps B, B helps A). Themselves = each one to himself (They hurt themselves: each was hurt). French se is often each other: ils se parlent = they talk to each other.",
        "Each other = l'un l'autre (They help each other : A aide B, B aide A). Themselves = chacun soi-même (They hurt themselves : chacun s'est blessé). Le se réciproque français se traduit souvent par each other : ils se parlent = they talk to each other."),
    "by_myself": L(
        "By myself / on my own = alone, without help: I did it by myself. I live on my own. Myself after a noun or pronoun adds emphasis: I painted it myself. Not 'by my own' or 'on myself'.",
        "By myself / on my own = seul, sans aide : I did it by myself. I live on my own. Myself après un nom ou un pronom insiste : I painted it myself (moi-même). Pas « by my own » ni « on myself »."),
    "this_that": L(
        "This / these = near you, or now. That / those = further away, or finished. These and those are plural: these shoes, those days. On the phone: This is Anna. Is that Tom?",
        "This / these = près de vous, ou maintenant. That / those = plus loin, ou terminé. These et those sont pluriels : these shoes, those days. Au téléphone : This is Anna. Is that Tom?"),
    "there_it": L(
        "There is / there are says something exists (il y a): There's a problem. There are two meetings today. It is points to something already known: There's a café on the corner. It's very good. Not 'It has a problem' for il y a.",
        "There is / there are indique que quelque chose existe (il y a) : There's a problem. There are two meetings today. It is renvoie à une chose déjà connue : There's a café on the corner. It's very good. Pas « It has a problem » pour il y a."),
    "there_agreement": L(
        "The verb agrees with the noun after it: there is + singular or uncountable (there is some milk), there are + plural (there are three rooms). Other tenses: there was / were, there has been / have been, there will be.",
        "Le verbe s'accorde avec le nom qui suit : there is + singulier ou indénombrable (there is some milk), there are + pluriel (there are three rooms). Autres temps : there was / were, there has been / have been, there will be."),
    "one_ones": L(
        "One / ones replaces a countable noun you have just said, to avoid repeating it: I don't like the red shirt. I prefer the blue one. These shoes are nicer than the old ones. Not for uncountables: I prefer white wine to red (not 'red one').",
        "One / ones remplace un nom dénombrable déjà mentionné, pour éviter de le répéter : I don't like the red shirt. I prefer the blue one (celle-là, la bleue). These shoes are nicer than the old ones. Pas avec les indénombrables : I prefer white wine to red (et non « red one »)."),
    "other_another": L(
        "Another + singular noun (another coffee = one more). Other + plural noun (other people). Others = other ones, with no noun (Some like it, others don't). The other(s) = the rest of a known group. Never 'anothers' or 'others people'.",
        "Another + nom singulier (another coffee = un autre, encore un). Other + nom pluriel (other people). Others = d'autres, sans nom (Some like it, others don't). The other(s) = l'autre / les autres d'un groupe connu. Jamais « anothers » ni « others people »."),
    "some_any_one": L(
        "Someone / something / somewhere in positive sentences and offers. Anyone / anything in questions and negatives. No one / nothing take a positive verb: Nobody came (not 'Nobody didn't come'). Anyone in a positive sentence = it doesn't matter who.",
        "Someone / something / somewhere dans les phrases affirmatives et les offres. Anyone / anything dans les questions et les négations. No one / nothing s'emploient avec un verbe affirmatif : Nobody came (et non « Nobody didn't come »). Anyone à l'affirmative = n'importe qui."),
    "everyone_singular": L(
        "Everyone, everybody, everything, someone, nobody take a singular verb: Everyone is here. Everything was ready. (But you can refer back with they: Everyone brought their laptop.)",
        "Everyone, everybody, everything, someone, nobody s'emploient avec un verbe au singulier : Everyone is here. Everything was ready. (Mais on peut reprendre avec they : Everyone brought their laptop.)"),
    "singular_they": L(
        "When you don't know or don't need to say if someone is a man or a woman, use they / them / their, even for one person: Someone left their umbrella. If a customer calls, tell them I'm out. Generic you = people in general (on).",
        "Quand on ne sait pas, ou qu'on n'a pas besoin de dire, si c'est un homme ou une femme, on emploie they / them / their, même pour une seule personne : Someone left their umbrella. If a customer calls, tell them I'm out. Le you générique = les gens en général (on)."),
}
