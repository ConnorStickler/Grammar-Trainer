"""Mistake library for the inversion and emphasis content bank."""
from common import L

MISTAKES = {
    "wrong_emphasis": L(
        "Check the structure: after a negative or limiting word at the start (never, rarely, only then), use question order (auxiliary + subject). For a cleft, use What ... is / It is ... that.",
        "Vérifiez la structure : après un mot négatif ou restrictif en tête (never, rarely, only then), on emploie l'ordre de la question (auxiliaire + sujet). Pour une phrase clivée : What ... is / It is ... that."),
    "inversion_aux": L(
        "After never, rarely, seldom, little, not only, hardly at the start, put the auxiliary before the subject, as in a question: Never have I seen... Rarely does she call. If there is no auxiliary, add do / does / did.",
        "Après never, rarely, seldom, little, not only, hardly en tête de phrase, on place l'auxiliaire avant le sujet, comme dans une question : Never have I seen... Rarely does she call. S'il n'y a pas d'auxiliaire, on ajoute do / does / did."),
    "inversion_verb_form": L(
        "After do / does / did, use the base verb: Rarely did we see him (not 'did we saw'). After have, the past participle: Never have I seen.",
        "Après do / does / did, on emploie la base verbale : Rarely did we see him (et non « did we saw »). Après have, le participe passé : Never have I seen."),
    "no_sooner": L(
        "No sooner ... than, but hardly / scarcely / barely ... when, usually with the past perfect: No sooner had I sat down than the phone rang. Hardly had we arrived when it started to rain.",
        "No sooner ... than, mais hardly / scarcely / barely ... when, en général avec le past perfect : No sooner had I sat down than the phone rang. Hardly had we arrived when it started to rain."),
    "not_only": L(
        "Not only + inversion ... but (also) + normal order: Not only did she finish early, but she (also) helped the others. Only the first part is inverted.",
        "Not only + inversion ... but (also) + ordre normal : Not only did she finish early, but she (also) helped the others. Seule la première partie est inversée."),
    "only_inversion": L(
        "With only when / only after / only if / not until, the inversion is in the MAIN clause, not in the only clause: Only when I got home did I realise. Not until Friday will we know.",
        "Avec only when / only after / only if / not until, l'inversion se fait dans la proposition PRINCIPALE, pas après only : Only when I got home did I realise. Not until Friday will we know."),
    "no_circumstances": L(
        "Under no circumstances, on no account, at no time, in no way are followed by inversion: Under no circumstances should you open this door. They already contain the negative, so no extra not.",
        "Under no circumstances, on no account, at no time, in no way sont suivis d'une inversion : Under no circumstances should you open this door. Ils contiennent déjà la négation : pas de not en plus."),
    "conditional_inversion": L(
        "In formal English you can drop if and invert: Had I known (= If I had known), Should you need (= If you need), Were I you / Were they to leave (= If I were / If they left). The negative is Had I not known, never 'Hadn't I known'.",
        "En anglais soutenu, on peut supprimer if et inverser : Had I known (= If I had known), Should you need (= If you need), Were I you / Were they to leave (= If I were / If they left). La négation : Had I not known, jamais « Hadn't I known »."),
    "so_such_inversion": L(
        "So + adjective / Such + be at the start take inversion: So tired was she that she fell asleep. Such was the noise that we left. Formal and literary.",
        "So + adjectif / Such + be en tête de phrase entraînent l'inversion : So tired was she that she fell asleep. Such was the noise that we left. Registre soutenu et littéraire."),
    "place_inversion": L(
        "After here, there or a place / direction at the start, a full verb can come before a NOUN subject: Here comes the bus. Down came the rain. With a pronoun, no inversion: Here it comes.",
        "Après here, there ou un lieu / une direction en tête, le verbe peut précéder un sujet NOM : Here comes the bus. Down came the rain. Avec un pronom, pas d'inversion : Here it comes."),
    "what_cleft": L(
        "What-clefts put the focus at the end: What I need is a holiday. The verb is is / was (singular). After What ... do, use the base verb or to: What we did was (to) call the client.",
        "La phrase clivée en What met l'accent à la fin : What I need is a holiday. Le verbe est is / was (singulier). Après What ... do, on emploie la base verbale ou to : What we did was (to) call the client."),
    "it_cleft": L(
        "It-clefts focus on one part: It was Sara who found the mistake. It's the price that worries me. Use who for people, that for both. Be agrees with the time: It is / It was.",
        "La phrase clivée en It met l'accent sur un élément : It was Sara who found the mistake. It's the price that worries me. Who pour les personnes, that dans tous les cas. Be s'accorde avec le temps : It is / It was."),
    "french_cest_qui": L(
        "C'est ... qui / que = It is (It was) ... who / that: C'est Paul qui a appelé = It was Paul who called (past). Ce que je veux, c'est... = What I want is... (no 'it is' after).",
        "C'est ... qui / que = It is (It was) ... who / that : C'est Paul qui a appelé = It was Paul who called (au passé). Ce que je veux, c'est... = What I want is... (sans « it is » ensuite)."),
    "emphatic_do": L(
        "For emphasis or contrast, stress do / does / did + base verb: I did tell you! She does like you. Not 'I did told you'. Do also makes polite imperatives warmer: Do sit down.",
        "Pour insister ou contredire, on accentue do / does / did + base verbale : I did tell you! She does like you. Pas « I did told you ». Do rend aussi l'impératif plus chaleureux : Do sit down."),
    "intensifiers": L(
        "Other ways to add emphasis: the very (the very best, at the very end), itself / myself (the manager himself called), on earth / ever after question words (What on earth...? Whatever happened?), at all in negatives (not at all).",
        "Autres moyens d'insister : the very (the very best, at the very end), itself / myself (the manager himself called), on earth / ever après un mot interrogatif (What on earth...? Whatever happened?), at all dans les négations (not at all)."),
}
