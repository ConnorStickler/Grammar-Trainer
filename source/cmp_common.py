"""Mistake library for the comparatives and superlatives content bank."""
from common import L

MISTAKES = {
    "wrong_comparison": L(
        "Check what you are comparing: two things (comparative: bigger, more expensive + than), one thing against all the others (superlative: the biggest, the most expensive), or two equal things (as ... as).",
        "Regardez ce que vous comparez : deux éléments (comparatif : bigger, more expensive + than), un élément par rapport à tous les autres (superlatif : the biggest, the most expensive), ou deux éléments égaux (as ... as)."),
    "double_comparative": L(
        "Use -er OR more, never both: faster (not 'more faster'), easier (not 'more easier'). The same for superlatives: the biggest (not 'the most biggest').",
        "On emploie -er OU more, jamais les deux : faster (et non « more faster »), easier (et non « more easier »). De même au superlatif : the biggest (et non « the most biggest »)."),
    "er_vs_more": L(
        "One-syllable adjectives take -er / -est (cheap, cheaper, the cheapest). Two syllables ending in -y take -ier / -iest (easy, easier). Most other adjectives of two or more syllables take more / the most (more expensive, the most modern).",
        "Les adjectifs d'une syllabe prennent -er / -est (cheap, cheaper, the cheapest). Ceux de deux syllabes en -y prennent -ier / -iest (easy, easier). La plupart des autres adjectifs de deux syllabes ou plus prennent more / the most (more expensive, the most modern)."),
    "spelling_er": L(
        "Spelling: double the final consonant after one short vowel (big → bigger, hot → hottest), add only -r after -e (nice → nicer), change -y to -i (happy → happier, easy → the easiest).",
        "Orthographe : on double la consonne finale après une seule voyelle brève (big → bigger, hot → hottest), on ajoute seulement -r après un -e (nice → nicer), le -y devient -i (happy → happier, easy → the easiest)."),
    "irregular_forms": L(
        "Irregular forms: good / well → better → the best; bad / badly → worse → the worst; far → further / farther → the furthest; little → less → the least; much / many → more → the most.",
        "Formes irrégulières : good / well → better → the best ; bad / badly → worse → the worst ; far → further / farther → the furthest ; little → less → the least ; much / many → more → the most."),
    "than_not_that": L(
        "After a comparative, use than: bigger than, more expensive than, less interesting than. Not that, as or of.",
        "Après un comparatif, on emploie than : bigger than, more expensive than, less interesting than. Pas that, as ni of."),
    "as_as_form": L(
        "For equal things, use as + adjective (base form) + as: as old as, not as good as. Not 'as old than', 'as older as' or 'so old as' in a positive sentence.",
        "Pour l'égalité, on emploie as + adjectif (forme de base) + as : as old as, not as good as. Pas « as old than », « as older as » ni « so old as » dans une phrase affirmative."),
    "the_superlative": L(
        "Superlatives need the (or a possessive): the cheapest hotel, the most difficult exam, my best friend.",
        "Le superlatif a besoin de the (ou d'un possessif) : the cheapest hotel, the most difficult exam, my best friend."),
    "superlative_in_of": L(
        "After a superlative, use in for places and groups (the highest mountain in Europe, the best player in the team) and of for a period or a list (the best day of my life, the cheapest of the three).",
        "Après un superlatif, on emploie in pour un lieu ou un groupe (the highest mountain in Europe, the best player in the team) et of pour une période ou une liste (the best day of my life, the cheapest of the three)."),
    "superlative_ever": L(
        "Superlative + present perfect + ever: It's the best film I've ever seen. French says jamais, but here English needs ever (not never).",
        "Superlatif + present perfect + ever : It's the best film I've ever seen. Le français dit « jamais », mais ici l'anglais emploie ever (et non never)."),
    "very_comparative": L(
        "Very can't go with a comparative. Use much, far, a lot, a bit or slightly: much cheaper, far more expensive, slightly better. With a superlative, use by far: by far the best.",
        "Very ne s'emploie pas avec un comparatif. On utilise much, far, a lot, a bit ou slightly : much cheaper, far more expensive, slightly better. Avec un superlatif, by far : by far the best."),
    "much_many_modifier": L(
        "Before more + plural noun, use many: many more people, many more chairs. Before more + uncountable or an adjective, use much: much more time, much more expensive.",
        "Devant more + nom pluriel, on emploie many : many more people, many more chairs. Devant more + indénombrable ou un adjectif, much : much more time, much more expensive."),
    "same_as": L(
        "Use the same as, similar to, different from: Your phone is the same as mine. It's similar to yours. (Not 'the same than', 'similar as'.)",
        "On dit the same as, similar to, different from : Your phone is the same as mine. It's similar to yours. (Pas « the same than », « similar as ».)"),
    "the_more_the": L(
        "To say that two things change together, use the + comparative ..., the + comparative: The more you practise, the better you get. Keep both the, and put the adjective straight after the more: the more tired I am.",
        "Pour dire que deux choses évoluent ensemble, on emploie the + comparatif ..., the + comparatif : The more you practise, the better you get. Gardez les deux the, et placez l'adjectif juste après the more : the more tired I am."),
    "and_comparative": L(
        "To show a change that continues, repeat the comparative with and: bigger and bigger, worse and worse, more and more difficult (not 'more difficult and more difficult').",
        "Pour exprimer une évolution continue, on répète le comparatif avec and : bigger and bigger, worse and worse, more and more difficult (et non « more difficult and more difficult »)."),
    "adverb_form": L(
        "Adverbs ending in -ly take more: more slowly, more carefully. Short adverbs that look like adjectives take -er: faster, harder, earlier. Well → better, badly → worse. Hardly means 'almost not'.",
        "Les adverbes en -ly prennent more : more slowly, more carefully. Les adverbes courts identiques à l'adjectif prennent -er : faster, harder, earlier. Well → better, badly → worse. Hardly signifie « à peine »."),
    "fewer_less": L(
        "Fewer + plural nouns (fewer cars, fewer people), less + uncountable nouns (less money, less time). In everyday speech you may hear less with plurals, but write fewer.",
        "Fewer + nom pluriel (fewer cars, fewer people), less + nom indénombrable (less money, less time). À l'oral, on entend parfois less avec un pluriel, mais à l'écrit employez fewer."),
    "french_que": L(
        "French que becomes than after a comparative (plus grand que = taller than) and as in an equal comparison (aussi grand que = as tall as).",
        "Le « que » français devient than après un comparatif (plus grand que = taller than) et as dans une comparaison d'égalité (aussi grand que = as tall as)."),
    "french_le_plus": L(
        "Le plus is the most only with long adjectives: le plus cher = the most expensive, but le plus grand = the biggest. Du monde = in the world. Le plus vite possible = as quickly as possible.",
        "Le plus se dit the most seulement avec les adjectifs longs : le plus cher = the most expensive, mais le plus grand = the biggest. Du monde = in the world. Le plus vite possible = as quickly as possible."),
    "french_plus_plus": L(
        "Plus ..., plus ... becomes the ..., the ... with a comparative: Plus on attend, plus c'est cher = The longer we wait, the more expensive it gets. Don't drop the, and keep the adjective next to more.",
        "Plus ..., plus ... devient the ..., the ... avec un comparatif : Plus on attend, plus c'est cher = The longer we wait, the more expensive it gets. Ne supprimez pas the, et gardez l'adjectif à côté de more."),
}
